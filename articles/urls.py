from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('materi/', views.article_list, name='article_list'),
    path('materi/<int:pk>/', views.article_detail, name='article_detail'),
]