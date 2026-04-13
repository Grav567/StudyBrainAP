from django.urls import path
from . import views

urlpatterns = [
    path('', views.main_test, name='main_test'),
    path('create/', views.create_test, name='create_test'),
    path('add_questions/<int:test_id>/', views.add_questions, name='add_questions'),
    path('edit_question/<int:test_id>/<int:question_id>/', views.edit_question, name='edit_question'),
    path('finish_test/<int:test_id>/', views.finish_test, name='finish_test'),
]