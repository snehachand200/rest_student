"""
URL configuration for project1 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.urls import path
from app1 import views
from app2 import views as app2_views
from rest_framework.routers import DefaultRouter

router=DefaultRouter()
router.register('viewset',app2_views.StudentViewSetView,basename='student_viewset'),
router.register('modelviewset',app2_views.StudentModelViewSet,basename='student_modelviewset'),

urlpatterns = [
    path('admin/', admin.site.urls),
    path('home',views.Home.as_view()),
    path('student',views.StudentsView.as_view()),
    path('detail/<int:id>',views.StudentDetailView.as_view()),
    path('stud/validate',views.StudentValidateView.as_view()),
    path('stud/update/<int:id>',views.StudentUpdateview.as_view()),
    path('student/model',views.StudentModelView.as_view()),
    path('student/model/<int:id>',views.StudentModelUpdateView.as_view()),
    
]+router.urls
