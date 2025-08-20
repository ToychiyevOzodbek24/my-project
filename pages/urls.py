from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('hobby/', views.hobby, name='hobby'),
    path('teacher/', views.teacher, name='teacher'),
]
