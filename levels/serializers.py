from rest_framework import serializers

from .models import (
    Lesson,
    LessonProgress,
    LessonQuestion,
    LessonTask,
    LessonTaskProgress,
    PlacementAssessment,
    PlacementQuestion,
    PlacementAnswer,
    SpeakingStage,
    LessonAnswerAttempt,
    StageExamAnswer,
    StageExamAttempt,
    StageExamQuestion,
)

class PlacementQuestionSerializer(
    serializers.ModelSerializer
):
    class Meta:
        model = PlacementQuestion
        fields = (
            "id",
            "number",
            "question_text",
            "minimum_sentences",
        )
        
        
class PlacementAssessmentSerializer(
    serializers.ModelSerializer
):
    assigned_stage_name = serializers.CharField(
        source="assigned_stage.name",
        read_only=True,
    )

    class Meta:
        model = PlacementAssessment
        fields = (
            "id",
            "status",
            "session",
            "assigned_stage",
            "assigned_stage_name",
            "overall_score",
            "grammar_score",
            "fluency_score",
            "vocabulary_score",
            "pronunciation_score",
            "feedback",
            "started_at",
            "completed_at",
        )
        read_only_fields = fields
        

class LessonQuestionSerializer(
    serializers.ModelSerializer
):
    class Meta:
        model = LessonQuestion
        fields = (
            "id",
            "number",
            "question_text",
            "minimum_sentences",
        )
        
        
class LessonTaskSerializer(
    serializers.ModelSerializer
):
    class Meta:
        model = LessonTask
        fields = (
            "id",
            "number",
            "task_type",
            "title",
            "instruction",
            "minimum_turns",
            "is_required",
        )
        read_only_fields = fields


class LessonTaskProgressSerializer(
    serializers.ModelSerializer
):
    task = LessonTaskSerializer(
        read_only=True,
    )

    class Meta:
        model = LessonTaskProgress
        fields = (
            "id",
            "task",
            "status",
            "turn_count",
            "score",
            "feedback",
            "started_at",
            "completed_at",
        )
        read_only_fields = fields
        

class LessonSerializer(serializers.ModelSerializer):
    tasks = serializers.SerializerMethodField()

    class Meta:
        model = Lesson
        fields = (
            "id",
            "number",
            "title",
            "description",
            "objective",
            "grammar_focus",
            "key_phrases",
            "roleplay_scenario",
            "final_task",
            "tasks",
        )
        read_only_fields = fields

    def get_tasks(self, lesson):
        tasks = lesson.tasks.filter(
            is_active=True
        ).order_by("number")

        return LessonTaskSerializer(
            tasks,
            many=True,
        ).data
        
    
class LessonProgressSerializer(
    serializers.ModelSerializer
):
    lesson_number = serializers.IntegerField(
        source="lesson.number",
        read_only=True,
    )
    lesson_title = serializers.CharField(
        source="lesson.title",
        read_only=True,
    )
    stage_name = serializers.CharField(
        source="lesson.stage.name",
        read_only=True,
    )

    class Meta:
        model = LessonProgress
        fields = (
            "id",
            "lesson",
            "lesson_number",
            "lesson_title",
            "stage_name",
            "status",
            "best_score",
            "attempts_count",
            "started_at",
            "mastered_at",
        )
        read_only_fields = fields
        
        
class SpeakingStageSerializer(
    serializers.ModelSerializer
):
    lessons = LessonSerializer(
        many=True,
        read_only=True,
    )

    class Meta:
        model = SpeakingStage
        fields = (
            "id",
            "number",
            "name",
            "description",
            "lessons",
        )
        
        
class PlacementAnswerSerializer(
    serializers.ModelSerializer
):
    class Meta:
        model = PlacementAnswer
        fields = (
            "id",
            "question",
            "transcript",
            "audio",
            "sentence_count",
            "answered_at",
            "updated_at",
        )
        read_only_fields = (
            "id",
            "sentence_count",
            "answered_at",
            "updated_at",
        )

    def validate_question(self, question):
        if not question.is_active:
            raise serializers.ValidationError(
                "Bu placement savoli faol emas."
            )

        return question
    
    
class LessonAnswerAttemptSerializer(
    serializers.ModelSerializer
):
    class Meta:
        model = LessonAnswerAttempt
        fields = (
            "id",
            "session",
            "question",
            "transcript",
            "audio",
            "assistance_level",
            "sentence_count",
            "evaluation_status",
            "overall_score",
            "grammar_score",
            "fluency_score",
            "vocabulary_score",
            "pronunciation_score",
            "mistakes",
            "corrected_answer",
            "suggestions",
            "feedback",
            "evaluation_error",
            "created_at",
            "updated_at",
        )
        read_only_fields = (
            "id",
            "sentence_count",
            "evaluation_status",
            "overall_score",
            "grammar_score",
            "fluency_score",
            "vocabulary_score",
            "pronunciation_score",
            "mistakes",
            "corrected_answer",
            "suggestions",
            "feedback",
            "evaluation_error",
            "created_at",
            "updated_at",
        )
        
class StageExamQuestionSerializer(
    serializers.ModelSerializer
):
    class Meta:
        model = StageExamQuestion
        fields = (
            "id",
            "number",
            "question_text",
            "minimum_sentences",
        )



class StageExamAnswerSerializer(serializers.ModelSerializer):
    class Meta:
        model = StageExamAnswer
        fields = (
            "id",
            "attempt",
            "question",
            "transcript",
            "audio",
            "sentence_count",
            "answered_at",
            "updated_at",
        )
        read_only_fields = (
            "id",
            "sentence_count",
            "answered_at",
            "updated_at",
        )
        validators = []

class StageExamAttemptSerializer(
    serializers.ModelSerializer
):
    stage_name = serializers.CharField(
        source="stage.name",
        read_only=True,
    )

    class Meta:
        model = StageExamAttempt
        fields = (
            "id",
            "stage",
            "stage_name",
            "session",
            "attempt_number",
            "status",
            "overall_score",
            "grammar_score",
            "fluency_score",
            "vocabulary_score",
            "pronunciation_score",
            "passed",
            "feedback",
            "started_at",
            "completed_at",
        )
        read_only_fields = fields