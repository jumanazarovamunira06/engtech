from datetime import timedelta
from unittest.mock import patch

from django.utils import timezone

from django.apps import apps
from django.contrib.auth.models import User
from django.test import TestCase, override_settings
from rest_framework.test import APIClient

from chat.models import Message, SessionFeedback, SpeakingSession
from levels.lesson_flow import get_stage_rows, is_staged_session
from levels.management.commands.seed_curriculum import task_data
from levels.models import (
    Lesson,
    LessonProgress,
    LessonTask,
    LessonTaskProgress,
    SpeakingStage,
)

import importlib

stage_migration = importlib.import_module(
    "levels.migrations.0014_lesson_stage_flow"
)

LESSON_ITEM = {
    "title": "Greetings",
    "objective": "Greet someone and introduce yourself.",
    "grammar_focus": "Be: I am; My name is",
    "key_phrases": ["Hello, my name is ...", "I am from ..."],
    "roleplay_scenario": "Meet a new classmate.",
    "final_task": "Introduce yourself in four sentences.",
}

GOOD = "Hello, my name is Aziz and I am from Tashkent."


def ai_result(**overrides):
    result = {
        "understanding_score": 90,
        "application_score": 85,
        "fluency_score": 80,
        "grammar_score": 85,
        "vocabulary_score": 80,
        "pronunciation_score": 0,
        "stages": [
            {"stage": stage, "score": 90, "feedback": "Yaxshi."}
            for stage in (
                "explanation",
                "guided_practice",
                "correction",
                "free_speaking",
                "final_check",
            )
        ],
        "strengths": ["Aniq gapirdi"],
        "mistakes": [],
        "review_rules": [],
        "next_lesson_tips": "Davom eting.",
        "feedback": "Yaxshi dars.",
    }
    result.update(overrides)
    return result


@override_settings(AI_PROVIDER="mock")
class LessonFlowTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("student", password="x")
        stage = SpeakingStage.objects.create(
            number=99, name="Beginner", description="-"
        )
        self.lesson = Lesson.objects.create(
            stage=stage,
            number=1,
            title=LESSON_ITEM["title"],
            objective=LESSON_ITEM["objective"],
            grammar_focus=LESSON_ITEM["grammar_focus"],
            key_phrases=LESSON_ITEM["key_phrases"],
            roleplay_scenario=LESSON_ITEM["roleplay_scenario"],
            final_task=LESSON_ITEM["final_task"],
        )

        for task in task_data(LESSON_ITEM, 1):
            LessonTask.objects.create(lesson=self.lesson, **task)

        LessonProgress.objects.create(
            user=self.user, lesson=self.lesson, status="available"
        )
        self.client = APIClient()
        self.client.force_authenticate(self.user)

    # --- yordamchilar ---------------------------------------------

    def start(self):
        response = self.client.post(
            f"/levels/api/lessons/{self.lesson.id}/start/"
        )
        self.assertIn(response.status_code, (200, 201))
        self.session_id = response.data["session"]
        return response.data["lesson_state"]

    def say(self, text, ai="OK."):
        response = self.client.post(
            "/chat/api/live-transcript/",
            {
                "session": self.session_id,
                "user_transcript": text,
                "ai_transcript": ai,
            },
            format="json",
        )
        self.assertEqual(response.status_code, 201)
        return response.data["lesson_state"]

    def signal(self, stage, status):
        return self.client.post(
            f"/levels/api/lessons/sessions/{self.session_id}/stage/",
            {"stage": stage, "status": status},
            format="json",
        ).data

    def statuses(self):
        session = SpeakingSession.objects.get(pk=self.session_id)
        return {
            row.task.task_type: row.status
            for row in get_stage_rows(session)
        }

    def finish(self, **data):
        return self.client.post(
            f"/chat/api/sessions/{self.session_id}/finish/",
            {"duration_seconds": 120, "speaking_seconds": 40, **data},
            format="json",
        )

    def run_strong_lesson(self):
        self.start()
        self.say(GOOD)
        self.signal("explanation", "completed")
        self.signal("guided_practice", "skipped")
        self.signal("correction", "skipped")
        self.say("I am a student. I like football.")
        self.say("I live in Tashkent with my family.")
        self.signal("free_speaking", "completed")
        self.say("My name is Aziz.")
        self.say("I am from Uzbekistan.")
        return self.say("I am twenty years old.")

    # --- testlar ---------------------------------------------------

    def test_strong_student_still_does_required_stages(self):
        state = self.start()
        self.assertEqual(state["current_stage"], "explanation")
        self.assertIn("CURRENT STAGE 1 of 5", state["instruction"])

        # Juda yaxshi birinchi javob darsni tugatmaydi
        self.say(GOOD)
        self.assertEqual(
            self.signal("free_speaking", "completed")["accepted"],
            False,
        )
        self.assertTrue(
            self.signal("explanation", "completed")["accepted"]
        )
        state = self.signal("guided_practice", "skipped")
        self.assertTrue(state["accepted"])
        self.assertEqual(state["current_stage"], "correction")
        self.assertFalse(state["can_finish"])

        state = self.run_strong_lesson_rest()
        self.assertTrue(state["all_done"])
        self.assertTrue(state["can_finish"])
        self.assertIn("ALL LESSON STAGES ARE COMPLETE", state["instruction"])

    def run_strong_lesson_rest(self):
        self.signal("correction", "skipped")
        self.say("I am a student.")
        # free_speaking bitta javob bilan yopilmaydi
        self.assertFalse(
            self.signal("free_speaking", "completed")["accepted"]
        )
        self.say("I like football.")
        self.assertTrue(
            self.signal("free_speaking", "completed")["accepted"]
        )
        # final_check: AI erta tugata olmaydi, 3 ta javobdan keyin
        # backend o'zi yopadi
        self.assertFalse(
            self.signal("final_check", "completed")["accepted"]
        )
        self.say("My name is Aziz.")
        self.say("I am from Uzbekistan.")
        return self.say("I am twenty years old.")

    def test_weak_student_gets_every_stage(self):
        self.start()
        # Yordam so'rovlari bosqichni oldinga surmaydi
        self.say("tushunmadim")
        self.say("bilmayman")
        self.assertEqual(self.statuses()["explanation"], "in_progress")

        # AI signal bermasa ham bosqichlar max javobdan keyin o'tadi
        answers = 3 + 2 + 2 + 4 + 3
        state = None
        changes = 0

        for index in range(answers):
            state = self.say(f"I am try answer {index}.")
            changes += bool(state["changed"])

        self.assertEqual(changes, 5)
        self.assertEqual(
            set(self.statuses().values()), {"completed"}
        )
        self.assertTrue(state["all_done"])

    def test_required_stage_cannot_be_skipped(self):
        self.start()
        state = self.signal("explanation", "skipped")
        self.assertFalse(state["accepted"])
        self.assertIn("required", state["message"])
        self.assertEqual(self.statuses()["explanation"], "in_progress")

    def test_correction_skipped_is_not_completed(self):
        self.run_strong_lesson()
        statuses = self.statuses()
        self.assertEqual(statuses["guided_practice"], "skipped")
        self.assertEqual(statuses["correction"], "skipped")

    @patch("chat.services.evaluate_staged_lesson")
    def test_skipped_stages_do_not_block_mastery(self, evaluate):
        evaluate.return_value = ai_result()
        self.run_strong_lesson()

        response = self.finish()
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.data["feedback_created"])
        self.assertTrue(response.data["lesson_result"]["lesson_complete"])

        progress = LessonProgress.objects.get(
            user=self.user, lesson=self.lesson
        )
        self.assertEqual(progress.status, "mastered")
        self.assertEqual(progress.best_score, 85)  # (90+85+80+85)/4

        skipped = LessonTaskProgress.objects.get(
            session_id=self.session_id,
            task__task_type="guided_practice",
        )
        self.assertEqual(skipped.status, "skipped")
        self.assertEqual(skipped.score, 0)

    @patch("chat.services.evaluate_staged_lesson")
    def test_final_check_required_for_completion(self, evaluate):
        evaluate.return_value = ai_result()
        self.start()
        self.say(GOOD)
        self.signal("explanation", "completed")
        self.signal("guided_practice", "skipped")
        self.signal("correction", "skipped")
        self.say("I am a student.")
        self.say("I like football.")
        self.signal("free_speaking", "completed")

        response = self.finish()
        self.assertFalse(response.data["lesson_result"]["lesson_complete"])
        progress = LessonProgress.objects.get(
            user=self.user, lesson=self.lesson
        )
        self.assertNotEqual(progress.status, "mastered")

    @patch("chat.services.evaluate_staged_lesson")
    def test_only_answered_stages_get_scores(self, evaluate):
        # AI javobsiz bosqichlarga ham ball qaytarsa, e'tiborga olinmaydi
        evaluate.return_value = ai_result()
        self.start()
        self.say(GOOD)
        self.say("I am from Tashkent and I study.")

        self.finish()
        rows = {
            row.task.task_type: row
            for row in get_stage_rows(
                SpeakingSession.objects.get(pk=self.session_id)
            )
        }
        self.assertEqual(rows["final_check"].score, 0)
        self.assertEqual(rows["free_speaking"].score, 0)
        self.assertEqual(rows["final_check"].status, "pending")

        blocks = evaluate.call_args.kwargs["stage_blocks"]
        self.assertIn("final_check (required) | status: not reached", blocks)
        self.assertIn(f"Student: {GOOD}", blocks)

    @patch("chat.services.evaluate_staged_lesson")
    def test_gemini_timeout_keeps_answers(self, evaluate):
        evaluate.side_effect = RuntimeError("timeout")
        self.run_strong_lesson()

        response = self.finish()
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.data["feedback_created"])

        session = SpeakingSession.objects.get(pk=self.session_id)
        self.assertEqual(session.status, "completed")
        self.assertEqual(
            Message.objects.filter(session=session, sender="user").count(),
            6,
        )
        self.assertEqual(self.statuses()["final_check"], "completed")

        # Gemini tiklangach qayta baholash ishlaydi
        evaluate.side_effect = None
        evaluate.return_value = ai_result()
        retry = self.client.post(
            f"/chat/api/sessions/{self.session_id}/retry-feedback/"
        )
        self.assertEqual(retry.status_code, 201)
        self.assertEqual(
            LessonProgress.objects.get(
                user=self.user, lesson=self.lesson
            ).status,
            "mastered",
        )

    @patch("chat.services.evaluate_staged_lesson")
    def test_durations_and_turn_count(self, evaluate):
        evaluate.return_value = ai_result()
        self.run_strong_lesson()
        self.finish(duration_seconds=100, speaking_seconds=500)

        session = SpeakingSession.objects.get(pk=self.session_id)
        # Faol vaqt haqiqiy vaqtdan, gapirish vaqti faol vaqtdan oshmaydi
        self.assertLessEqual(session.duration, 100)
        self.assertEqual(
            session.speaking_duration,
            min(500, session.duration),
        )
        self.assertEqual(session.turn_count, 6)
        feedback = SessionFeedback.objects.get(session=session)
        self.assertEqual(feedback.details["understanding_score"], 90)


@override_settings(AI_PROVIDER="mock")
class CompatibilityTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("old", password="x")
        stage = SpeakingStage.objects.create(
            number=98, name="Beginner", description="-"
        )
        self.lesson = Lesson.objects.create(
            stage=stage, number=1, title="Old", objective="Old goal",
            final_task="Say four sentences.",
        )
        # Eski tartib: 5 vazifa, roleplay bilan, final_check yo'q
        for number, task_type in enumerate(
            ["explanation", "guided_practice", "correction",
             "roleplay", "free_speaking"],
            start=1,
        ):
            LessonTask.objects.create(
                lesson=self.lesson, number=number,
                task_type=task_type, title=task_type,
                instruction="-", minimum_turns=2,
            )
        self.client = APIClient()
        self.client.force_authenticate(self.user)

    def test_migration_moves_old_lessons_to_new_order(self):
        session = SpeakingSession.objects.create(
            user=self.user, title="Old", lesson=self.lesson,
            status="completed",
        )
        old_task = LessonTask.objects.get(
            lesson=self.lesson, task_type="roleplay"
        )
        LessonTaskProgress.objects.create(
            session=session, task=old_task, status="needs_retry",
            score=40,
        )

        stage_migration.update_lesson_tasks(apps, None)

        tasks = {
            task.task_type: task
            for task in LessonTask.objects.filter(lesson=self.lesson)
        }
        self.assertFalse(tasks["roleplay"].is_active)
        self.assertFalse(tasks["guided_practice"].is_required)
        self.assertTrue(tasks["final_check"].is_required)
        self.assertEqual(tasks["final_check"].number, 6)
        # Tarix saqlangan
        self.assertEqual(
            LessonTaskProgress.objects.get(session=session).score, 40
        )
        self.assertFalse(is_staged_session(session))

    @patch("chat.services.evaluate_teacher_lesson")
    def test_old_session_uses_old_evaluator(self, evaluate):
        session = SpeakingSession.objects.create(
            user=self.user, title="Old", lesson=self.lesson,
            status="completed",
        )
        Message.objects.create(
            session=session, sender="user",
            content="Hello my name is Aziz and I am from Tashkent.",
        )
        LessonProgress.objects.create(
            user=self.user, lesson=self.lesson, status="in_progress"
        )
        evaluate.return_value = {
            "overall_score": 70, "grammar_score": 70,
            "fluency_score": 70, "vocabulary_score": 70,
            "pronunciation_score": 0, "mistakes": [],
            "suggestions": "-", "feedback": "-", "tasks": [],
        }

        response = self.client.post(
            f"/chat/api/sessions/{session.id}/retry-feedback/"
        )
        self.assertEqual(response.status_code, 201)
        self.assertTrue(evaluate.called)

    def test_roleplay_still_independent(self):
        response = self.client.post(
            "/roleplay/api/start/",
            {"situation": "At the airport"},
            format="json",
        )
        self.assertEqual(response.status_code, 201)
        session_id = response.data["session"]

        saved = self.client.post(
            "/chat/api/live-transcript/",
            {"session": session_id, "user_transcript": "Here is my passport."},
            format="json",
        )
        self.assertEqual(saved.status_code, 201)
        self.assertNotIn("lesson_state", saved.data)

        finished = self.client.post(
            f"/chat/api/sessions/{session_id}/finish/",
            {"duration_seconds": 30, "speaking_seconds": 10},
            format="json",
        )
        self.assertEqual(finished.status_code, 200)
        self.assertNotIn("lesson_result", finished.data)

    def test_time_saved_without_finish(self):
        session = SpeakingSession.objects.create(
            user=self.user, title="Aeroportda"
        )
        # Sessiya 5 daqiqa oldin boshlangan
        SpeakingSession.objects.filter(pk=session.pk).update(
            started_at=timezone.now() - timedelta(minutes=5)
        )
        url = f"/chat/api/sessions/{session.pk}/progress/"

        self.client.post(url, {"duration_seconds": 15, "speaking_seconds": 6}, format="json")
        data = self.client.post(
            url, {"duration_seconds": 15, "speaking_seconds": 4}, format="json"
        ).data
        self.assertEqual(data, {"duration": 30, "speaking_duration": 10})

        # Ochiq turgan vaqtdan oshmaydi (sekin muhitda bir necha
        # soniya o'tishi mumkin, shuning uchun zaxira kengroq)
        data = self.client.post(url, {"duration_seconds": 9999}, format="json").data
        self.assertLessEqual(data["duration"], 305)

        # Yakunlashda oldin saqlangan vaqt yo'qolmaydi
        Message.objects.create(session=session, sender="user", content="Hi")
        self.client.post(
            f"/chat/api/sessions/{session.pk}/finish/",
            {"duration_seconds": 0, "speaking_seconds": 0},
            format="json",
        )
        session.refresh_from_db()
        self.assertGreaterEqual(session.duration, 30)
        self.assertEqual(session.status, "completed")

    def test_analytics_still_work(self):
        for url in (
            "/analytics/dashboard/",
            "/analytics/analysis/",
            "/analytics/usage/?period=weekly",
            "/chat/api/history/",
        ):
            self.assertEqual(self.client.get(url).status_code, 200, url)
