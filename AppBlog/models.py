from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Blog(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='post_author')
    blog_title = models.CharField(max_length=264, verbose_name='Put a title' )
    slug= models.SlugField(max_length=264, unique=True)
    blog_content = models.TextField(verbose_name='Content')
    blog_image = models.ImageField(upload_to='blog_images', verbose_name='Upload an image')
    published_date = models.DateTimeField(auto_now_add=True, verbose_name='Date of publication')
    updated_date = models.DateTimeField(auto_now=True, verbose_name='Date of last update')
    
    class Meta:
        ordering = ['-published_date']
        
    
    def __str__(self):  
        return self.blog_title
    
class comment(models.Model):
    blog = models.ForeignKey(Blog, on_delete=models.CASCADE, related_name='blog_comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user_comments')
    comment_text = models.TextField(verbose_name='')
    comment_date = models.DateTimeField(auto_now_add=True, verbose_name='Date of comment creation')
    class Meta:
        ordering = ['-comment_date']
    def __str__(self):
        return f'Comment by {self.user.username} on {self.blog.blog_title}'


class Like(models.Model):
    blog = models.ForeignKey(Blog, on_delete=models.CASCADE, related_name='blog_likes')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user_likes')
    created_date = models.DateTimeField(auto_now_add=True, verbose_name='Date of like')

    class Meta:
        unique_together = ('blog', 'user')

    def __str__(self):
        return f'{self.user.username} likes {self.blog.blog_title}'