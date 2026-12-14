from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('upload/', views.upload_document, name = 'upload_document'),
    path('delete/<int:id>/', views.delete_document, name='delete_document'),
    path('edit/<int:id>/', views.edit_document, name='edit_document'),
    
]