from django.conf import settings
from django.core.validators import MaxValueValidator,MinValueValidator
from django.db import models

class SpeakingStage(models.Model):
    number = models.PositiveSmallIntegerField(
        unique=True
    )
    name = models.CharField(
        max_length=100
    )
    description = models.TextField()
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["number"]

    def __str__(self):
        return f"Stage {self.number} - {self.name}"


class Lesson(models.Model):
    stage = models.ForeignKey(
        SpeakingStage,
        on_delete=models.CASCADE,
        related_name="lessons",
    )
    number = models.PositiveSmallIntegerField()
    title = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    objective = models.TextField()
    
    grammar_focus = models.TextField(
        blank=True,
    )

    key_phrases = models.JSONField(
        default=list,
        blank=True,
    )

    roleplay_scenario = models.TextField(
        blank=True,
    )

    final_task = models.TextField(
        blank=True,
    )
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["stage", "number"]
        constraints = [
            models.UniqueConstraint(
                fields=["stage", "number"],
                name="unique_lesson_number_per_stage",
            )
        ]

    def __str__(self):
        return (
            f"{self.stage.name} - "
            f"Lesson {self.number}: {self.title}"
        )
        

class LessonTask(models.Model):
    TASK_TYPES = [
        ("explanation", "Explanation"),
        ("guided_practice", "Guided practice"),
        ("correction", "Correction practice"),
        # Eski darslar tarixi uchun qoldirilgan, yangi darslarda
        # roleplay alohida bo'lim (roleplay ilovasi).
        ("roleplay", "Role-play"),
        ("free_speaking", "Free speaking"),
        ("final_check", "Final knowledge check"),
    ]

    lesson = models.ForeignKey(
        Lesson,
        on_delete=models.CASCADE,
        related_name="tasks",
    )

    number = models.PositiveSmallIntegerField()

    task_type = models.CharField(
        max_length=30,
        choices=TASK_TYPES,
    )

    title = models.CharField(
        max_length=150,
    )

    instruction = models.TextField(
        help_text=(
            "Foydalanuvchiga ko‘rsatiladigan "
            "yoki aytiladigan topshiriq."
        ),
    )

    coach_guidance = models.TextField(
        blank=True,
        help_text=(
            "AI bu topshiriqni qanday olib "
            "borishi kerakligi."
        ),
    )

    success_criteria = models.TextField(
        blank=True,
        help_text=(
            "Topshiriq bajarilgan deb hisoblash "
            "uchun talablar."
        ),
    )

    minimum_turns = models.PositiveSmallIntegerField(
        default=1,
        help_text=(
            "AI va foydalanuvchi o‘rtasidagi "
            "eng kam suhbat navbatlari."
        ),
    )

    is_required = models.BooleanField(
        default=True,
    )

    is_active = models.BooleanField(
        default=True,
    )

    class Meta:
        ordering = [
            "lesson",
            "number",
        ]
        constraints = [
            models.UniqueConstraint(
                fields=["lesson", "number"],
                name="unique_task_number_per_lesson",
            )
        ]

    def __str__(self):
        return (
            f"{self.lesson.title} - "
            f"Task {self.number}: {self.title}"
            
            
        )
        
        
class LessonTaskProgress(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("in_progress", "In progress"),
        ("completed", "Completed"),
        ("skipped", "Skipped"),
        # Eski sessiyalar tarixi uchun
        ("not_started", "Not started"),
        ("needs_retry", "Needs retry"),
    ]

    session = models.ForeignKey(
        "chat.SpeakingSession",
        on_delete=models.CASCADE,
        related_name="task_progress",
    )

    task = models.ForeignKey(
        LessonTask,
        on_delete=models.CASCADE,
        related_name="session_progress",
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="pending",
    )

    turn_count = models.PositiveIntegerField(
        default=0,
    )

    score = models.PositiveSmallIntegerField(
        default=0,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(100),
        ],
    )

    feedback = models.TextField(
        blank=True,
    )

    started_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    completed_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["session", "task"],
                name="unique_task_progress_per_session",
            )
        ]

    def __str__(self):
        return (
            f"Session {self.session_id} - "
            f"{self.task.title}: {self.status}"
        )
        
        
class LessonQuestion(models.Model):
    lesson=models.ForeignKey(
        Lesson,
        on_delete=models.CASCADE,
        related_name="questions",
    )
    number=models.PositiveSmallIntegerField()
    question_text=models.TextField()
    answer_guidance=models.TextField()
    hint = models.TextField(
        blank=True
    )
    example_answer = models.TextField(
        blank=True
    )
    minimum_sentences =models.PositiveSmallIntegerField(
        default=1
    )
    is_active=models.BooleanField(
        default=True
    )
    
    
    class Meta:
        ordering = ["lesson","number"]
        constraints =[
            models.UniqueConstraint(
                fields=["lesson","number"],
                name="unique_question_number_per_lesson",
            )
        ]
       
    def __str__(self):
        return(
            f"{self.lesson.title}-"
            f"Question {self.number}"
        )
        

class LessonProgress(models.Model):
    STATUS_CHOICES = [
        ("locked","Locked"),
        ("available","Available"),
        ("in_progress","In progress"),
        ("mastered","Mastered"),
    ]
    
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="lesson_progress",
    )
    lesson = models.ForeignKey(
        Lesson,
        on_delete=models.CASCADE,
        related_name="user_progress",
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="locked",
    )
    
    best_score = models.PositiveSmallIntegerField(
        default=0,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(100),
        ],
    )
    
    attempts_count=models.PositiveIntegerField(
        default=0
    )
    
    started_at =models.DateTimeField(
        null=True,
        blank=True,
    )
    
    mastered_at=models.DateTimeField(
        null=True,
        blank=True,
    )
    
    updated_at=models.DateTimeField(
        auto_now=True
    )
    
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user","lesson"],
                name="unique_lesson_progress_per_user",
            )
        ]
        
    def __str__(self):
        return (
            f"{self.user.username} -"
            f"{self.lesson.title}: {self.status}"
        )
        

class PlacementQuestion(models.Model):
    stage = models.ForeignKey(
        SpeakingStage,
        on_delete=models.SET_NULL,
        related_name="placement_questions",
        null=True,
        blank=True,
    )
    number = models.PositiveSmallIntegerField(
        unique=True
    )   
    question_text = models.TextField()
    answer_guidance = models.TextField()
    minimum_sentences = models.PositiveSmallIntegerField(
        default=1
    )
    is_active = models.BooleanField(
        default=True
    )
    
    class Meta:
        ordering = ["number"]
        
    def __str__(self):
        return f"Placement question {self.number}"
    
    
class PlacementAssessment(models.Model):
    STATUS_CHOICES = [
        ("not_started", "Not started"),
        ("in_progress", "In progress"),
        ("completed", "Completed"),
    ]
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="placement_assessment",
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="not_started",
    )

    session = models.OneToOneField(
        "chat.SpeakingSession",
        on_delete=models.SET_NULL,
        related_name="placement_assessment",
        null=True,
        blank=True,
    )

    assigned_stage = models.ForeignKey(
        SpeakingStage,
        on_delete=models.SET_NULL,
        related_name="placement_results",
        null=True,
        blank=True,
    )
    overall_score = models.PositiveSmallIntegerField(
        null=True,
        blank=True,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(100),
        ],
    )
    grammar_score = models.PositiveSmallIntegerField(
        null=True,
        blank=True,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(100),
        ],
    )
    fluency_score = models.PositiveSmallIntegerField(
        null=True,
        blank=True,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(100),
        ],
    )
    vocabulary_score = models.PositiveSmallIntegerField(
        null=True,
        blank=True,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(100),
        ],
    )
    pronunciation_score = models.PositiveSmallIntegerField(
        null=True,
        blank=True,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(100),
        ],
    )
    
    feedback = models.TextField(
        blank=True
    )
    started_at = models.DateTimeField(
        null=True,
        blank=True,
    )
    completed_at = models.DateTimeField(
        null=True,
        blank=True,
    )
    created_at = models.DateTimeField(
        auto_now_add=True
    )
    updated_at = models.DateTimeField(
        auto_now=True
    )
    
    def __str__(self):
        return (
            f"{self.user.username} - "
            f"Placement: {self.status}"
        )
        
class LessonQuestionResult(models.Model):
    progress = models.ForeignKey(
        LessonProgress,
        on_delete=models.CASCADE,
        related_name="question_results",
    )
    question = models.ForeignKey(
        LessonQuestion,
        on_delete=models.CASCADE,
        related_name="user_results",
    )
    best_score = models.PositiveSmallIntegerField(
        default=0,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(100),
        ],
    )
    is_mastered = models.BooleanField(
        default=False
    )
    ASSISTANCE_CHOICES = [
        ("none", "No assistance"),
        ("hint", "Hint used"),
        ("example", "Example used"),
    ]

    assistance_level = models.CharField(
        max_length=10,
        choices=ASSISTANCE_CHOICES,
        default="none",
    )
    attempts_count = models.PositiveIntegerField(
        default=0
    )
    feedback = models.TextField(
        blank=True
    )
    updated_at = models.DateTimeField(
        auto_now=True
    )
    
    
    class Meta:
        ordering = ["question__number"]
        constraints = [
            models.UniqueConstraint(
                fields=["progress", "question"],
                name="unique_question_result_per_progress",
            )
        ]
        
    def __str__(self):
        return (
            f"{self.progress.user.username} - "
            f"Question {self.question.number}: "
            f"{self.best_score}%"
        )
    
    
class PlacementAnswer(models.Model):
    assessment = models.ForeignKey(
        PlacementAssessment,
        on_delete=models.CASCADE,
        related_name="answers",
    )

    question = models.ForeignKey(
        PlacementQuestion,
        on_delete=models.CASCADE,
        related_name="answers",
    )    
    transcript = models.TextField()
    
    audio = models.FileField(
        upload_to="placement_audio/",
        null=True,
        blank=True,
    )
    
    sentence_count = models.PositiveSmallIntegerField(
        default=0
    )
    
    answered_at = models.DateTimeField(
        auto_now_add=True
    )
    
    updated_at = models.DateTimeField(
        auto_now=True
    )
    
    class Meta:
        ordering = ["question__number"]
        constraints = [
            models.UniqueConstraint(
                fields=["assessment", "question"],
                name="unique_placement_answer_per_question",
            )
        ]
        
    def __str__(self):
        return (
            f"{self.assessment.user.username} - "
            f"Placement question {self.question.number}"
        )
        

class LessonAnswerAttempt(models.Model):
    ASSISTANCE_CHOICES = [
        ("none", "No assistance"),
        ("hint", "Hint used"),
        ("example", "Example used"),
    ]

    progress = models.ForeignKey(
        LessonProgress,
        on_delete=models.CASCADE,
        related_name="answer_attempts",
    )

    question = models.ForeignKey(
        LessonQuestion,
        on_delete=models.CASCADE,
        related_name="answer_attempts",
    )
    
    session = models.ForeignKey(
        "chat.SpeakingSession",
        on_delete=models.SET_NULL,
        related_name="lesson_answer_attempts",
        null=True,
        blank=True,
    )
    
    transcript = models.TextField()

    audio = models.FileField(
        upload_to="lesson_audio/",
        null=True,
        blank=True,
    )
    assistance_level = models.CharField(
        max_length=10,
        choices=ASSISTANCE_CHOICES,
        default="none",
    )

    sentence_count = models.PositiveSmallIntegerField(
        default=0
    )
    
    overall_score = models.PositiveSmallIntegerField(
        null=True,
        blank=True,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(100),
        ],
    )
    grammar_score = models.PositiveSmallIntegerField(
        null=True,
        blank=True,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(100),
        ],
    )
    fluency_score = models.PositiveSmallIntegerField(
        null=True,
        blank=True,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(100),
        ],
    )
    vocabulary_score = models.PositiveSmallIntegerField(
        null=True,
        blank=True,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(100),
        ],
    )
    pronunciation_score = models.PositiveSmallIntegerField(
        null=True,
        blank=True,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(100),
        ],
    )
    
    EVALUATION_STATUS_CHOICES = [
        ("pending", "Pending"),
        ("completed", "Completed"),
        ("failed", "Failed"),
    ]

    evaluation_status = models.CharField(
        max_length=20,
        choices=EVALUATION_STATUS_CHOICES,
        default="pending",
    )

    evaluation_error = models.TextField(
        blank=True
    )
    mistakes = models.JSONField(
        default=list,
        blank=True,
    )

    corrected_answer = models.TextField(
        blank=True
    )

    suggestions = models.TextField(
        blank=True
    )
    feedback = models.TextField(
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )
    
    class Meta:
        ordering = ["created_at"]

    def __str__(self):
        return (
            f"{self.progress.user.username} - "
            f"Question {self.question.number} - "
            f"Attempt {self.id}"
        )
        
        
        
class StageExamQuestion(models.Model):
    stage = models.ForeignKey(
        SpeakingStage,
        on_delete=models.CASCADE,
        related_name="exam_questions",
    )
    number = models.PositiveSmallIntegerField()
    question_text = models.TextField()
    answer_guidance = models.TextField()
    minimum_sentences = (
        models.PositiveSmallIntegerField(
            default=1
        )
    )
    is_active = models.BooleanField(
        default=True
    )

    class Meta:
        ordering = ["stage", "number"]
        constraints = [
            models.UniqueConstraint(
                fields=["stage", "number"],
                name=(
                    "unique_stage_exam_question_number"
                ),
            )
        ]

    def __str__(self):
        return (
            f"{self.stage.name} exam - "
            f"Question {self.number}"
        )


class StageExamAttempt(models.Model):
    STATUS_CHOICES = [
        ("in_progress", "In progress"),
        ("completed", "Completed"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="stage_exam_attempts",
    )
    stage = models.ForeignKey(
        SpeakingStage,
        on_delete=models.CASCADE,
        related_name="exam_attempts",
    )
    session = models.OneToOneField(
        "chat.SpeakingSession",
        on_delete=models.SET_NULL,
        related_name="stage_exam_attempt",
        null=True,
        blank=True,
    )
    attempt_number = (
        models.PositiveSmallIntegerField(
            default=1
        )
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="in_progress",
    )
    overall_score = (
        models.PositiveSmallIntegerField(
            null=True,
            blank=True,
            validators=[
                MinValueValidator(0),
                MaxValueValidator(100),
            ],
        )
    )
    grammar_score = (
        models.PositiveSmallIntegerField(
            null=True,
            blank=True,
            validators=[
                MinValueValidator(0),
                MaxValueValidator(100),
            ],
        )
    )
    fluency_score = (
        models.PositiveSmallIntegerField(
            null=True,
            blank=True,
            validators=[
                MinValueValidator(0),
                MaxValueValidator(100),
            ],
        )
    )
    vocabulary_score = (
        models.PositiveSmallIntegerField(
            null=True,
            blank=True,
            validators=[
                MinValueValidator(0),
                MaxValueValidator(100),
            ],
        )
    )
    pronunciation_score = (
        models.PositiveSmallIntegerField(
            null=True,
            blank=True,
            validators=[
                MinValueValidator(0),
                MaxValueValidator(100),
            ],
        )
    )
    passed = models.BooleanField(
        default=False
    )
    feedback = models.TextField(
        blank=True
    )
    started_at = models.DateTimeField(
        auto_now_add=True
    )
    completed_at = models.DateTimeField(
        null=True,
        blank=True,
    )
    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = [
            "-started_at",
        ]
        constraints = [
            models.UniqueConstraint(
                fields=[
                    "user",
                    "stage",
                    "attempt_number",
                ],
                name=(
                    "unique_stage_exam_attempt_number"
                ),
            )
        ]

    def __str__(self):
        return (
            f"{self.user.username} - "
            f"{self.stage.name} exam "
            f"attempt {self.attempt_number}"
        )


class StageExamAnswer(models.Model):
    attempt = models.ForeignKey(
        StageExamAttempt,
        on_delete=models.CASCADE,
        related_name="answers",
    )
    question = models.ForeignKey(
        StageExamQuestion,
        on_delete=models.CASCADE,
        related_name="answers",
    )
    transcript = models.TextField()
    audio = models.FileField(
        upload_to="stage_exam_audio/",
        null=True,
        blank=True,
    )
    sentence_count = (
        models.PositiveSmallIntegerField(
            default=0
        )
    )
    answered_at = models.DateTimeField(
        auto_now_add=True
    )
    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ["question__number"]
        constraints = [
            models.UniqueConstraint(
                fields=["attempt", "question"],
                name=(
                    "unique_stage_exam_answer"
                ),
            )
        ]

    def __str__(self):
        return (
            f"{self.attempt.user.username} - "
            f"{self.attempt.stage.name} - "
            f"Question {self.question.number}"
        )