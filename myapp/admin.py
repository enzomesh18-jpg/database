from django.contrib import admin
from django.contrib.auth.models import User
from django.db.models.signals import post_migrate

# Register your models here.
admin.site.register(post)
admin.site.register(User)
