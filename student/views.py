from django.shortcuts import render, redirect, get_object_or_404
from tests.models import Test, Question, Answer, StudentResult
from users.models import User
from news.models import Artiles
from users.models import Teacher



def main(request):
    news = Artiles.objects.all()
    last_name = request.user.last_name
    first_name = request.user.first_name
    return render(request, 'student/main.html',{'news': news, 'last_name': last_name,'first_name': first_name})

def get_grade(percent):
    if percent >= 90:
        return '5 (Отлично)'
    elif percent >= 70:
        return '4 (Хорошо)'
    elif percent >= 50:
        return '3 (Удовлетворительно)'
    else:
        return '2 (Неудовлетворительно)'

def student_testEst(request):
    passed = StudentResult.objects.filter(student=request.user).values_list('test_id',flat=True)  # список тестов только их айди которые были пройденны
    testsEst = Test.objects.filter(id__in=passed)  # оставляет
    results = StudentResult.objects.filter(student=request.user).select_related('test')

    # Добавляем процент к каждому результату
    for r in results:
        percent = int(r.score / r.total * 100) if r.total > 0 else 0
        r.grade = get_grade(percent)

    return render(request, 'student/resultss.html', { 'testsEst': testsEst,'results': results})

def student_tests(request):
    # Страница со списком всех доступных тестов
    # Что возвращаем: шаблон с контекстом {'tests': ...}
    passed=StudentResult.objects.filter(student=request.user).values_list('test_id',flat=True)#список тестов только их айди которые были пройденны
    tests = Test.objects.exclude(id__in=passed)#убирает
    return render(request, 'student/tests_list.html', {'tests':tests})


def take_test(request, test_id):
    # Загрузка конкретного теста и его вопросов
    test = get_object_or_404(Test, id=test_id)

    # Получаем все вопросы для данного теста в виде списка (порядок сохранён в БД)
    questions = list(Question.objects.filter(test=test))
    total = len(questions)  # общее число вопросов в тесте

    # Номер текущего вопроса передаётся как параметр GET 'num'
    # По умолчанию берем первый вопрос (0)
    num = int(request.GET.get('num', 0))

    # Если пройдены все вопросы, перенаправляем к результатам
    if num >= total:
        return redirect('result', test_id=test.id)

    # Текущий вопрос и варианты ответов к нему
    question = questions[num]
    answers = Answer.objects.filter(question=question)

    # Рендерим страницу теста: тест, текущий вопрос, варианты ответов, номер и общее число
    return render(request, 'student/take_test.html', {
        'test': test,
        'question': question,
        'answers': answers,
        'num': num,
        'total': total,
    })


def save_answer(request, test_id, num):
    # Сохраняем выбранный пользователем ответ в сессии
    # Ключ хранится как 'test_<test_id>' для разделения между тестами
    key = f'test_{test_id}'
    saved = request.session.get(key, {})
    saved[str(num)] = request.POST.get('answer')  # id выбранного варианта
    request.session[key] = saved

    # Переходим к следующему вопросу (num + 1)
    return redirect(f'/student/take_test/{test_id}/?num={num + 1}')


def result(request, test_id):
    # Формирование результата по завершении теста
    test = get_object_or_404(Test, id=test_id)
    passed = StudentResult.objects.filter(student=request.user).values_list('test_id',
                                                                            flat=True)  # список тестов только их айди которые были пройденны
    testsEst = Test.objects.filter(id__in=passed)  # оставляет
    # Все вопросы данного теста (для подсчета total и соответствия ответов)
    questions = list(Question.objects.filter(test=test))
    total = len(questions)

    # Из сессии вытаскиваем сохранённые ответы пользователя
    saved = request.session.get(f'test_{test_id}', {})

    # Подсчет очков: проверяем каждый ответ на соответствие правильному
    score = 0
    for i, q in enumerate(questions):
        aid = saved.get(str(i))  # id ответа пользователя для i-того вопроса
        if aid:
            ans = Answer.objects.get(id=aid)
            if ans.is_correct:
                score += 1

    # Сохранение результата в БД
    StudentResult.objects.create(
        student=request.user,
        test=test,
        score=score,
        total=total
    )

    # Очистка сохранённых ответов для данного теста в сессии
    if f'test_{test_id}' in request.session:
        del request.session[f'test_{test_id}']

    # Отдаём страницу с результатами: тест, набранные очки, общее число вопросов и процент
    return redirect('student_testEst')