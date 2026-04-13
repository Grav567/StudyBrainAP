from django.shortcuts import render, redirect, get_object_or_404
from users.models import Teacher
from .models import Test, Question, Answer

def main_test(request):
    return render(request, 'main_test.html')

def create_test(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        teacher = Teacher.objects.get(user=request.user)
        test = Test.objects.create(title=title, teacher=teacher)
        return redirect('add_questions', test_id=test.id)
    return render(request, 'create_test.html')

def add_questions(request, test_id):
    #это тест к которому добав вопросы
    test = get_object_or_404(Test, id=test_id)

    #тут идет  созд теста
    if request.method == 'POST':
        question = Question.objects.create(
            test=test,
            text=request.POST.get('question_text')
        )
        #связть с js когда препод добав варинты ответов
        for i in range(10):
            answer = request.POST.get(f'answer_{i}')
            if not answer:
                break
                #в бдшку
            Answer.objects.create(
                question=question, # к какому вопросу относится
                text=answer,  # текст ответа
                is_correct=(i+1 == int(request.POST.get('correct')))
            )
        return redirect('add_questions', test_id=test.id)
    #все вопросы из бд для в хтмл количе
    questions = Question.objects.filter(test=test)

    return render(request, 'add_questions.html', {
        'test': test,
        'questions': questions
    })

def edit_question(request, test_id, question_id):

    #вопросы и ответы
    question = get_object_or_404(Question, id=question_id, test__id=test_id)
    answers = Answer.objects.filter(question=question)

    #уже идет обновление вопросов
    if request.method == 'POST':
        question.text = request.POST.get('question_text')
        question.save()
        # цикл как пара
        for i, ans in enumerate(answers):
            ans.text = request.POST.get(f'answer_{i}')
            ans.is_correct = (i+1 == int(request.POST.get('correct')))
            ans.save()
        return redirect('add_questions', test_id=test_id)

    return render(request, 'edit_question.html', {
        'test': question.test,
        'question': question,
        'answers': answers
    })

def finish_test(request, test_id):
    test = get_object_or_404(Test, id=test_id)
    return redirect('teacherHome')