from django.db import models
from users.models import Teacher

class Artiles(models.Model):
    title = models.CharField('Название',max_length=50)
    anons = models.CharField('Описание', max_length=250)
    full_text=models.TextField('Новость')
    teacher = models.ForeignKey(Teacher,on_delete=models.CASCADE)#для сохранения автора
    def __str__(self):
        return self.title


    def get_absolute_url(self):
        return f'/news/{self.id}'
    class Meta:
        verbose_name='Новость'
        verbose_name_plural = 'Новсть'