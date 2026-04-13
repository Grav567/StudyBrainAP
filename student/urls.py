from django.urls import path
from . import views

urlpatterns = [
    path('main/', views.main, name='student_main'),
    path('tests/', views.student_tests, name='student_tests'),
    path('student_testEst/', views.student_testEst, name='student_testEst'),
    path('take_test/<int:test_id>/', views.take_test, name='take_test'),
    path('save_answer/<int:test_id>/<int:num>/', views.save_answer, name='save_answer'),
    path('result/<int:test_id>/', views.result, name='result'),
]