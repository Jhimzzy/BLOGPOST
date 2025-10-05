from django.db import models

# Create your models here.

class blogpostt (models.Model):
    title = models.CharField(max_length=256)
    content = models.CharField()
    author = models.CharField(max_length=256)
    date = models.DateTimeField('date published')

    def __str__(self):
        return self.title


class Comment(models.Model):
    post = models.ForeignKey(blogpostt, on_delete=models.CASCADE, related_name="comments")
    author = models.CharField(max_length=100)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comment by {self.author}"
    

#class Comment(models.Model):
    #post = models.ForeignKey(blogpostt, on_delete=models.CASCADE)
    #author = models.CharField(max_length=100, default="Guest")
    #content = models.TextField()
    #date = models.DateTimeField('date published')

