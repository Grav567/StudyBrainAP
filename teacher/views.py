from django.http import HttpResponse
from django.shortcuts import render, redirect
from users.models import Teacher
from tests.models import StudentResult
from news.models import Artiles
from tests.models import Test

# Create your views here.

def teacherHome(request):
    teacher = Teacher.objects.get(user=request.user)
    news_list = Artiles.objects.filter(teacher=teacher)
    tests = Test.objects.filter(teacher=teacher)

    return render(request, 'home_teacher.html', {
        'teacher': teacher,
        'news_list': news_list,
        'tests': tests,
    })

def get_grade(percent):
    if percent >= 90:
        return '5 (Отлично)'
    elif percent >= 70:
        return '4 (Хорошо)'
    elif percent >= 50:
        return '3 (Удовлетворительно)'
    else:
        return '2 (Неудовлетворительно)'

def result(request):
    # Все результаты всех учеников
    results = StudentResult.objects.all()
    students = StudentResult.objects.select_related('student')

    for r in results:
        r.percent = int(r.score / r.total * 100) if r.total > 0 else 0
        r.grade = get_grade(r.percent)
    return render(request, 'results.html', {'results': results, 'students':students})


def delete_all_tests(request):
    teacher = Teacher.objects.get(user=request.user)
    tests = Test.objects.filter(teacher=teacher)

    for test in tests:
        test.delete()
    return redirect('teacherHome')