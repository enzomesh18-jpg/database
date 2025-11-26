from typing import clear_overloads

from django.db import models

# Create your models here.
class MyModel(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
    author=models.CharField(max_length=100)

    def __str__(self):
        return self.title

