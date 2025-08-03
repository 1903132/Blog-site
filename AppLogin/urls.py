from django.urls import path, include
from AppLogin import views
from django.conf import settings
from django.contrib.staticfiles.urls import static, staticfiles_urlpatterns
app_name = 'AppLogin'
urlpatterns = [
        path("signup/", views.signup, name='signup'),
        path("login/", views.login_user, name='login'), 
        path("logout/", views.logout_user, name='logout'), 
        path("profile/", views.profile, name='profile'),
        path("change_profile/", views.user_change, name='change_profile'),
        path("password/", views.password_change, name='change_password'),
        path("profile_pic_change/", views.pro_picture_change, name='profile_pic_change'),
        path("profile_pic_change_again/", views.pro_picture_change_again, name='profile_pic_change_again'),

]

