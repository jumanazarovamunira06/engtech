from rest_framework import serializers

from levels.serializers import (
    LessonAnswerAttemptSerializer,
)

from .models import (
    DailyPractice,
    Message,
    SessionFeedback,
    SpeakingSession,
)


class SpeakingSessionSerializer(
    serializers.ModelSerializer
):
    class Meta:
        model = SpeakingSession
        fields = "__all__"
        read_only_fields = (
            "user",
            "daily_practice",
            "started_at",
            "ended_at",
            "duration",
            "status",
        )


class MessageSerializer(
    serializers.ModelSerializer
):
    class Meta:
        model = Message
        fields = "__all__"
        read_only_fields = (
            "sender",
            "message_type",
            "is_corrected",
            "created_at",
        )


class ChatRequestSerializer(
    serializers.Serializer
):
    session = serializers.IntegerField()
    message = serializers.CharField()
    audio = serializers.FileField(
        required=False
    )


class SessionFeedbackSerializer(
    serializers.ModelSerializer
):
    class Meta:
        model = SessionFeedback
        fields = "__all__"


class SpeakingSessionHistorySerializer(
    serializers.ModelSerializer
):
    lesson_title = serializers.CharField(
        source="lesson.title",
        read_only=True,
        allow_null=True,
    )
    messages = MessageSerializer(
        many=True,
        read_only=True,
    )
    answer_attempts = (
        LessonAnswerAttemptSerializer(
            source="lesson_answer_attempts",
            many=True,
            read_only=True,
        )
    )
    feedback = serializers.SerializerMethodField()

    class Meta:
        model = SpeakingSession
        fields = (
            "id",
            "title",
            "session_type",
            "lesson",
            "lesson_title",
            "started_at",
            "ended_at",
            "duration",
            "status",
            "messages",
            "answer_attempts",
            "feedback",
        )

    def get_feedback(self, session):
        feedback = (
            session.feedbacks
            .order_by("-created_at")
            .first()
        )

        if feedback is None:
            return None

        return SessionFeedbackSerializer(
            feedback
        ).data


class DailyPracticeListSerializer(
    serializers.ModelSerializer
):
    session_count = (
        serializers.SerializerMethodField()
    )
    total_duration = (
        serializers.SerializerMethodField()
    )
    total_minutes = (
        serializers.SerializerMethodField()
    )
    lesson_titles = (
        serializers.SerializerMethodField()
    )
    average_score = (
        serializers.SerializerMethodField()
    )

    class Meta:
        model = DailyPractice
        fields = (
            "id",
            "date",
            "session_count",
            "total_duration",
            "total_minutes",
            "lesson_titles",
            "average_score",
            "created_at",
            "updated_at",
        )

    def get_session_count(self, practice):
        return len(practice.sessions.all())

    def get_total_duration(self, practice):
        return sum(
            session.duration
            for session in practice.sessions.all()
        )

    def get_total_minutes(self, practice):
        return (
            self.get_total_duration(practice)
            // 60
        )

    def get_lesson_titles(self, practice):
        titles = []

        for session in practice.sessions.all():
            title = (
                session.lesson.title
                if session.lesson is not None
                else session.title
            )

            if title not in titles:
                titles.append(title)

        return titles

    def get_average_score(self, practice):
        session_scores = []

        for session in practice.sessions.all():
            feedback = (
                session.feedbacks
                .order_by("-created_at")
                .first()
            )

            if feedback is None:
                continue

            scores = [
                feedback.grammar_score,
                feedback.fluency_score,
                feedback.vocabulary_score,
            ]

            if feedback.pronunciation_score > 0:
                scores.append(
                    feedback.pronunciation_score
                )

            session_scores.append(
                sum(scores) / len(scores)
            )

        if not session_scores:
            return None

        return round(
            sum(session_scores)
            / len(session_scores)
        )


class DailyPracticeDetailSerializer(
    serializers.ModelSerializer
):
    sessions = SpeakingSessionHistorySerializer(
        many=True,
        read_only=True,
    )
    total_duration = (
        serializers.SerializerMethodField()
    )
    total_minutes = (
        serializers.SerializerMethodField()
    )

    class Meta:
        model = DailyPractice
        fields = (
            "id",
            "date",
            "total_duration",
            "total_minutes",
            "sessions",
            "created_at",
            "updated_at",
        )

    def get_total_duration(self, practice):
        return sum(
            session.duration
            for session in practice.sessions.all()
        )

    def get_total_minutes(self, practice):
        return (
            self.get_total_duration(practice)
            // 60
        )