from django.contrib import admin
from django.urls import path
from .import views
from django.urls import include
from django.conf import settings
from django.contrib.staticfiles.urls import static, staticfiles_urlpatterns
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),
    path("account/", include("AppLogin.urls")), 
    path("blog/", include("AppBlog.urls")),
    path('',views.index,name='index'),  # Default route for blog
]
urlpatterns += staticfiles_urlpatterns()
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
