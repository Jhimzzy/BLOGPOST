from django.contrib import admin

# Register your models here.
from .models import blogpostt, Comment

admin.site.register(blogpostt)
admin.site.register(Comment)