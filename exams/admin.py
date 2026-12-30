
from django.contrib import admin
from .models import Exam, Question, Attempt, Answer


class QuestionInline(admin.TabularInline):
    model = Question
    extra = 1


@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'opens_at',
        'closes_at',
        'duration',
        'is_published',
        'results_released'
    )

    list_filter = ('is_published', 'results_released')
    search_fields = ('title',)
    inlines = [QuestionInline]


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('text', 'exam', 'correct_option', 'marks')
    list_filter = ('exam',)


@admin.register(Attempt)
class AttemptAdmin(admin.ModelAdmin):
    list_display = (
        'student',
        'exam',
        'started_at',
        'deadline',
        'submitted_at',
        'score'
    )


@admin.register(Answer)
class AnswerAdmin(admin.ModelAdmin):
    list_display = ('attempt', 'question', 'selected_option', 'saved_at')
