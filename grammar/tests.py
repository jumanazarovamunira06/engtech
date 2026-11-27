from unittest.mock import patch

from django.contrib.auth.models import User
from django.test import TestCase, override_settings
from rest_framework.test import APIClient

from grammar.models import (
    GrammarLevel,
    GrammarMessage,
    GrammarPractice,
    GrammarTopic,
)


@override_settings(AI_PROVIDER="mock")
class GrammarTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("student", password="x")
        level = GrammarLevel.objects.create(number=1, name="Beginner")
        self.topic = GrammarTopic.objects.create(
            level=level, number=1, title="Present Simple",
            pattern="he works", explanation="-s qo'shiladi.",
            examples=[{"en": "He works.", "uz": "U ishlaydi.", "situation": "Kasb"}],
        )
        self.other = GrammarTopic.objects.create(
            level=level, number=2, title="To be", explanation="am/is/are",
        )
        self.client = APIClient()
        self.client.force_authenticate(self.user)

    def test_curriculum_lists_all_topics_open(self):
        data = self.client.get("/grammar/api/curriculum/").data
        level = data["levels"][0]
        self.assertEqual(level["topic_count"], 2)
        topics = level["sections"][0]["topics"]
        self.assertEqual(len(topics), 2)
        # Barcha mavzular ochiq: progress 0 bo'lsa ham ko'rinadi
        self.assertEqual(topics[0]["correct_count"], 0)

    def test_topic_detail_has_examples(self):
        data = self.client.get(f"/grammar/api/topics/{self.topic.id}/").data
        self.assertEqual(len(data["topic"]["examples"]), 1)
        self.assertEqual(data["correct_count"], 0)
        self.assertEqual(data["messages"], [])

    @patch("grammar.views.practice_grammar")
    def test_correct_sentence_increments_count(self, ai):
        ai.return_value = {
            "reply": "Zo'r!", "is_sentence": True, "is_correct": True
        }
        r = self.client.post(
            f"/grammar/api/topics/{self.topic.id}/",
            {"message": "He works in a bank."}, format="json",
        )
        self.assertEqual(r.status_code, 200)
        self.assertTrue(r.data["is_correct"])
        self.assertEqual(r.data["correct_count"], 1)
        self.assertEqual(
            GrammarMessage.objects.filter(
                practice__topic=self.topic, sender="user"
            ).count(),
            1,
        )

    @patch("grammar.views.practice_grammar")
    def test_wrong_sentence_does_not_increment(self, ai):
        ai.return_value = {
            "reply": "He goes bo'ladi.", "is_sentence": True, "is_correct": False
        }
        r = self.client.post(
            f"/grammar/api/topics/{self.topic.id}/",
            {"message": "He go to work."}, format="json",
        )
        self.assertFalse(r.data["is_correct"])
        self.assertEqual(r.data["correct_count"], 0)

    @patch("grammar.views.practice_grammar")
    def test_question_is_not_counted(self, ai):
        ai.return_value = {
            "reply": "Tushuntiraman...", "is_sentence": False, "is_correct": False
        }
        r = self.client.post(
            f"/grammar/api/topics/{self.topic.id}/",
            {"message": "qoidani tushuntir"}, format="json",
        )
        self.assertEqual(r.data["correct_count"], 0)
        self.assertFalse(r.data["is_sentence"])

    @patch("grammar.views.practice_grammar")
    def test_ai_failure_keeps_message(self, ai):
        ai.side_effect = RuntimeError("timeout")
        r = self.client.post(
            f"/grammar/api/topics/{self.topic.id}/",
            {"message": "He works."}, format="json",
        )
        self.assertEqual(r.status_code, 503)
        # Foydalanuvchi xabari saqlanadi
        self.assertEqual(
            GrammarMessage.objects.filter(sender="user").count(), 1
        )
        self.assertEqual(
            GrammarPractice.objects.get(
                user=self.user, topic=self.topic
            ).correct_count,
            0,
        )

    def test_empty_message_rejected(self):
        r = self.client.post(
            f"/grammar/api/topics/{self.topic.id}/",
            {"message": "   "}, format="json",
        )
        self.assertEqual(r.status_code, 400)
