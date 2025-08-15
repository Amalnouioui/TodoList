"""
URL configuration for first_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.contrib import admin
from django.urls import path,re_path #regular expression path

from  .views import (home_page,about_us,example_page
)
from blog.views import(blogPostDetails_Page)
urlpatterns = [

    re_path(r'^pages?/$',about_us),
    path('amal/', home_page),
    path('about/',about_us),
    path('contact/',example_page),
    path('detail/<str:slug>',blogPostDetails_Page),
    # re_path(r'^detail/(?P<id_post>\d+)/$',blogPostDetails_Page),
    path('admin/', admin.site.urls)

]
