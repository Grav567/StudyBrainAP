from django.contrib.auth import get_user_model
from django.db import models
from users.models import Teacher

User = get_user_model()

class Test(models.Model):
    title = models.CharField(max_length=100)  #название теста
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)  #учитель который его создал

class Question(models.Model):
    test = models.ForeignKey(Test, on_delete=models.CASCADE) #к какому тесту относится
    text = models.CharField(max_length=500)#текст вопрос

class Answer(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE) #к какому вопросу относится
    text = models.CharField(max_length=200) #текст ответа
    is_correct = models.BooleanField(default=False) #да нет

class StudentResult(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Ученик')
    test = models.ForeignKey(Test, on_delete=models.CASCADE, verbose_name='Тест')
    score = models.IntegerField(verbose_name='Правильных ответов')
    total = models.IntegerField(verbose_name='Всего вопросов')
    date = models.DateTimeField(auto_now_add=True, verbose_name='Дата прохождения')
    class Meta:
        verbose_name = 'Результат ученика'
        verbose_name_plural = 'Результаты учеников'

    def __str__(self):
        return f'{self.student.username} - {self.test.title} набрал {self.score} из {self.total}'