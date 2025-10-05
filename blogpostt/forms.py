from django import forms
from .models import blogpostt, Comment


class blogposttForm(forms.ModelForm):
    class Meta:
        model = blogpostt
        fields = "__all__"

class blogcommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = "__all__"
