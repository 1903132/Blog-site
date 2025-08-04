from django import forms
from AppBlog.models import Blog, comment

class commentForm(forms.ModelForm):
    class Meta:
        model = comment
        fields = ['comment_text']
   