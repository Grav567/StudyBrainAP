from django.urls import path, include
from . import views

urlpatterns = [
    path('login/',views.LoginUser.as_view(), name='login'),
    path('logout/',views.logout_user, name='logout'),
    path('register/',views.register, name='register'),
    path('home/',views.admins, name='admins'),
    path('all-teacher/', views.all_teachers, name='all_teacher'),
    path('all-student/', views.all_student, name='all_student'),
    path('create-teacher/', views.create_teacher, name='create_teacher'),
    path('delete-teacher/', views.delete_teacher, name='delete_teacher'),
]