"""jobportal URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
<<<<<<< HEAD
    https://docs.djangoproject.com/en/3.0/topics/http/urls/
=======
    https://docs.djangoproject.com/en/2.0/topics/http/urls/
>>>>>>> e1897e4631bb5cf96f8d3c17dcbbe99544e3f68b
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
<<<<<<< HEAD
# from django.contrib import admin
# from django.urls import path

# urlpatterns = [
#     path('admin/', admin.site.urls),
# ]
from django.contrib import admin
from django.urls import path
from job.views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',index,name="index"),
    path('admin_login',admin_login,name='admin_login'),
    path('user_login',user_login,name='user_login'),
    path('recruiter_login',recruiter_login,name='recruiter_login'),
    path('user_signup',user_signup,name='user_signup'),
    path('user_signup',recruiter_signup,name='recruiter_signup'),


]+static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
=======
from django.contrib import admin
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.urls),
]
>>>>>>> e1897e4631bb5cf96f8d3c17dcbbe99544e3f68b
