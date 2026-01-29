from django.urls import path
from . import views

urlpatterns = [
    path('', views.list_app, name='list'),
    path('add/', views.add_app, name='add'),
    path('edit/<int:id>/', views.edit_app, name='edit'),
    path('delete/<int:id>/', views.delete_app, name='delete'),
]