from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import QuizViewSet, QuestionViewSet, QuizAttemptViewSet, OptionViewSet
from . import views

router = DefaultRouter()
router.register(r'quizzes', QuizViewSet, basename='quizzes')
router.register(r'questions', QuestionViewSet, basename='questions')
router.register(r'options', OptionViewSet, basename='options')
router.register(r'attempts', QuizAttemptViewSet, basename='attempts')

urlpatterns = [
    path('', include(router.urls)),

    # UI pages
    path("quiz/login/", views.login_view, name="quiz_login"),
    path("quiz/attempt/<int:attempt_id>/", views.quiz_view, name="quiz_attempt"),

    # APIs (Part A/B/C)
    path("quiz/api/autosave/", views.autosave_api, name="autosave_api"),
    path("quiz/api/answers/", views.load_answers_api, name="load_answers_api"),
    path("quiz/api/submit/", views.submit_api, name="submit_api"),
    path("quiz/api/proctor/log/", views.log_proctor_event_api, name="proctor_log_api"),

    # Admin results
    path("quiz/admin/results/", views.admin_results_view, name="admin_results"),
]
