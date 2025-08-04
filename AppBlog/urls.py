from django.urls import path
from AppBlog import views
app_name = 'AppBlog'
urlpatterns = [
    path('', views.blogList.as_view(), name='blog_list'), 
    path('create/', views.createBlog.as_view(), name='create_blog'),
    path('details/<path:slug>/', views.blogDetails, name='blog_details'),
    path('like/<int:pk>/', views.likeBlog, name='like_blog'),
    path('unlike/<int:pk>/', views.unlikeBlog, name='unlike_blog'),
    path('my_blogs/', views.MyBlogs.as_view(), name='my_blogs'),
    path('edit_blog/<int:pk>/', views.editBlog.as_view(), name='edit_blog'),
] 