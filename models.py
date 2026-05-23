from django.db import models
from django.urls import reverse
from datetime import datetime
from django.contrib import admin
from django.contrib.auth.models import User

class Blog(models.Model):
    title = models.CharField(
        max_length=200,
        verbose_name="Заголовок",
        help_text="Введите заголовок статьи"
    )
    
    description = models.TextField(
        verbose_name="Краткое содержание",
        help_text="Введите краткое описание статьи"
    )
    
    content = models.TextField(
        verbose_name="Полное содержание",
        help_text="Введите полный текст статьи"
    )

    image = models.ImageField(
        upload_to='blog_images/',
        null=True,
        blank=True,
        verbose_name="Изображение статьи"
    )
    
    posted = models.DateTimeField(
        default=datetime.now,
        db_index=True,
        verbose_name="Опубликована"
    )
    
    author = models.ForeignKey(
        User,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        verbose_name="Автор"
    )

    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('blog_detail', args=[str(self.id)])
    
    class Meta:
        verbose_name = "Статья блога"
        verbose_name_plural = "Статьи блога"
        ordering = ['-posted']

admin.site.register(Blog)


class Comment(models.Model):
    """Модель для комментариев к статьям блога"""
    
    text = models.TextField(
        verbose_name="Текст комментария",
        help_text="Введите ваш комментарий"
    )
    
    date = models.DateTimeField(
        default=datetime.now,
        verbose_name="Дата добавления"
    )
    
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name="Автор"
    )
    
    post = models.ForeignKey(
        Blog,
        on_delete=models.CASCADE,
        related_name='comments',
        verbose_name="Статья"
    )
    
    def __str__(self):
        return f"Комментарий от {self.author} к {self.post}"
    
    class Meta:
        verbose_name = "Комментарий"
        verbose_name_plural = "Комментарии"
        ordering = ['-date']  

admin.site.register(Comment)