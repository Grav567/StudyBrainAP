from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class Teacher(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='teacher_profile'
    )


    middle_name = models.CharField(
        max_length=100,
        verbose_name='Отчество',
        blank=True
    )

    subject = models.CharField(
        max_length=200,
        verbose_name='Предмет'
    )

    # Дата добавления
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата добавления'
    )

    def __str__(self):
        return f"{self.user.last_name} {self.user.first_name} - {self.subject}"

    class Meta:
        verbose_name = 'Учитель'
        verbose_name_plural = 'Учителя'