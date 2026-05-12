from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),  # Homepage
    path('destination/<int:id>/', views.detail, name='detail'),  # Detail page
]