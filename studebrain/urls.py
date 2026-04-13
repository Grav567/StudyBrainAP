from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',include('main.urls'),name='home'),
    path('news/',include('news.urls')),
    path('users/', include(('users.urls', 'users'), namespace='users')),
    path('admins/',include('users.urls',),name='admins'),
    path('student/',include('student.urls'),name = 'student'),
    path('teacher/',include('teacher.urls'),name = 'teacher'),
    path('tests/', include('tests.urls'))

]
