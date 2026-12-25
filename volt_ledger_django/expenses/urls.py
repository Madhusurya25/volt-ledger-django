from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('add/', views.add_expense, name='add_expense'),
    path('history/', views.history, name='history'),
    path('delete/<int:pk>/', views.delete_expense, name='delete_expense'),
]
