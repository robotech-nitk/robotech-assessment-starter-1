from django.contrib import admin
from .models import Quiz, Question, Option, QuizAttempt, Answer, ProctorEvent

admin.site.register(Quiz)
admin.site.register(Question)
admin.site.register(Option)
admin.site.register(QuizAttempt)
admin.site.register(Answer)
admin.site.register(ProctorEvent)
