from django.urls import path
from AppBlog import views
app_name = 'AppBlog'
urlpatterns = [
    path('', views.blog_list, name='blog_list'), 
    path('create/', views.createBlog.as_view(), name='create_blog'),
]