from django.db import models
from django.contrib.auth.models import User 

# Create your models here.


class Post(models.Model):
    create_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    update_at = models.DateTimeField(auto_now=True, null=True, blank=True)
    title = models.CharField(max_length=255)
    content = models.TextField()
    user = models.ForeignKey(User, null=True, blank=True, on_delete=models.CASCADE)

    # Обязательно: метод указывает, куда переходить ПОСЛЕ создания записи
    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('post_detail', kwargs={'pk': self.pk})

class Comment(models.Model):
    text = models.TextField()
    create_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    user = models.ForeignKey(Post, null=True, blank=True, on_delete=models.CASCADE)

