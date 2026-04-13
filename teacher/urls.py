from . import views
from news.views import createNews
from django.urls import path, include
urlpatterns = [
    path('Home/', views.teacherHome,name='teacherHome'),
    path('create/', createNews,name='createNews'),
    path('delete_all_tests/', views.delete_all_tests, name='delete_all_tests'),
    path('results/', views.result, name='teacher_results'),
]