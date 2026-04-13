from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.views import LoginView
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login,logout
from django.urls import reverse, reverse_lazy
from django.views import View
from .models import Teacher, User
from .forms import LoginForm, RegistrationForm


#def login_user(request):
#    if request.method == 'POST':
#        form = LoginForm(request.POST)
#        if form.is_valid():
#            cd = form.cleaned_data
#         user = authenticate(request,
#                            username=cd['username'],
#                              password=cd['password'])
#           if user and user.is_active:
#               login(request, user)
#               return redirect('home')  # или куда нужно
#   else:
#      form = LoginForm()
#
#   return render(request, 'users/login.html', {'form': form})


class LoginUser(LoginView):
    form_class = LoginForm
    template_name = 'users/login.html'
    extra_context = {'title':'Авторизация'}



    def dispatch(self, request, *args, **kwargs):
        if request.method == 'POST':
            username = request.POST.get('username')
            password = request.POST.get('password')
            if username == 'admin' and password == 'admin':
                return redirect('admins')
            return super().dispatch(request, *args, **kwargs)
        return super().dispatch(request, *args, **kwargs)

    def get_success_url(self):
        if self.request.user.is_authenticated and self.request.user.is_staff:
            return reverse_lazy('teacherHome')
        else:
            return reverse_lazy('student_main')

def logout_user(request):
    logout(request)
    return HttpResponseRedirect(reverse('users:login'))

def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            return render(request, 'users/register_done.html')
    else:
        form = RegistrationForm()
    return render(request,'users/register.html',{'form':form})

def admins(request):
    teachers = Teacher.objects.all().select_related('user')
    teachersCount=teachers.count()
    students = User.objects.filter(is_staff=False)
    studentCount=students.count()
    print("Количество учителей в БД:", teachers.count())
    return render(request, 'users/admin_panel.html', {
        'teachers': teachers,
        'students': students,
        'teachersCount':teachersCount,
        'studentCount':studentCount
    })


def delete_teacher(request):
    if request.method == 'POST':
        teacher_id = request.POST.get('teacher_id') #ВВОД ИЗ HTML ПОЛЬЗОВАТ.
        try:
            teacher = Teacher.objects.get(id=teacher_id)

            teacher.delete()
            teacher.user.delete()

            messages.success(request, 'Учитель удалён')
        except Teacher.DoesNotExist:
            messages.error(request, 'Учитель не найден')
        return redirect('delete_teacher')

    teachers = Teacher.objects.all()

    return render(request, 'users/delete_teacher.html', {'teachers': teachers})



def create_teacher(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        middle_name = request.POST.get('middle_name')
        username = request.POST.get('username')
        password = request.POST.get('password')
        subject = request.POST.get('name_pred')

        if not all([first_name, last_name, username, password, subject]):
            messages.error(request, 'Заполните все обязательные поля!')
            return redirect('admins')


        if User.objects.filter(username=username).exists():
            messages.error(request, f'Логин {username} уже занят!')
            return redirect('admins')

        #Создаем пользователя
        user = User.objects.create_user(
            username=username,
            password=password,
            first_name=first_name,
            last_name=last_name,
            is_staff=True
        )

        # 2. Создаем запись в таблице Teacher
        Teacher.objects.create(
            user=user,
            middle_name=middle_name,
            subject=subject
        )

        messages.success(request, f'Учитель {first_name} {last_name} успешно создан!')
        return redirect('all_teacherёёё')

    return render(request, 'users/create_teacher.html')

def all_teachers(request):
    teachers = Teacher.objects.all()
    return render(request, 'users/all_teachers.html', {
        'teachers': teachers
        })


def all_student(request):
    students = User.objects.filter(is_staff=False)
    return render(request, 'users/all_student.html', {
        'students': students
    })