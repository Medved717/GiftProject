from django.db import models
from django.conf import settings


class Course(models.Model):
    title = models.CharField(
        max_length=100,
        verbose_name="Название курса",
        help_text="Введите название курса.",
    )
    preview = models.ImageField(
        upload_to="educations/media/preview",
        verbose_name="Изображение курса",
        help_text="Загрузите изображение урока",
        blank=True,
        null=True,
    )
    description = models.TextField(
        verbose_name="Описание", help_text="Введите описание.", blank=True, null=True
    )

    owner = models.ForeignKey(settings.AUTH_USER_MODEL, verbose_name='Владелец курса', on_delete=models.SET_NULL, blank=True, null=True)

    class Meta:
        verbose_name = "Курс"
        verbose_name_plural = "Курсы"
        ordering = ("title",)
