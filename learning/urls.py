from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('quiz/<str:skill_name>/', views.get_quiz_questions),
    path('submit-quiz/', views.submit_quiz),
    path('analyze/<int:user_id>/<str:skill_name>/', views.analyze_skill_gap),
    path('dashboard/<int:user_id>/', views.user_dashboard),
]
