from django.contrib import admin
from .models import (

    Lesson,
    LessonTask,
    LessonTaskProgress,
    LessonQuestion,
    LessonProgress,
    PlacementAssessment,
    PlacementQuestion,
    LessonQuestionResult,
    PlacementAnswer,
    LessonAnswerAttempt,
    SpeakingStage,
    StageExamAnswer,
    StageExamAttempt,
    StageExamQuestion,

    

    )

admin.site.register(SpeakingStage)
admin.site.register(Lesson)
admin.site.register(LessonQuestion)
admin.site.register(LessonProgress)
admin.site.register(PlacementQuestion)
admin.site.register(PlacementAssessment)
admin.site.register(LessonQuestionResult)
admin.site.register(PlacementAnswer)
admin.site.register(LessonAnswerAttempt)
admin.site.register(StageExamQuestion)
admin.site.register(StageExamAttempt)
admin.site.register(StageExamAnswer)
admin.site.register(LessonTask)
admin.site.register(LessonTaskProgress)

# Register your models here.
