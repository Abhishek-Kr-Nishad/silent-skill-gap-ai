from django.contrib import admin
from .models import Skill, QuizQuestion, CodingQuestion, QuizAttempt, CodingAttempt, SkillGapResult

admin.site.register(Skill)
admin.site.register(QuizQuestion)
admin.site.register(CodingQuestion)
admin.site.register(QuizAttempt)
admin.site.register(CodingAttempt)
admin.site.register(SkillGapResult)
