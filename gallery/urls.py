from django.urls import path
from . import views

urlpatterns = [
    path('', views.gallery_list, name='gallery_list'),
    path('<int:pk>/', views.product_detail, name='product_detail'),
]