from django.contrib import admin
from AppBlog.models import Blog, comment, Like
# Register your models here.
admin.site.register(Blog)
admin.site.register(comment)    
admin.site.register(Like)