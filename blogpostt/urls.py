
from django.urls import path
from blogpostt import views

urlpatterns = [
    path("", views.blog_list, name="blog_list"),
    path("blogpostt/<int:pk>/", views.blog_detail, name="blog_detail"),
    path("blogpostt/new/", views.blog_create, name="blog_create"),
    path("blogpostt/<int:pk>/edit/", views.blog_update, name="blog_update"),
    path("blogpostt/<int:pk>/delete/", views.blog_delete, name="blog_delete"),
]
