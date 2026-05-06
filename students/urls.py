from django.urls import path

from . import views

app_name = 'students'

urlpatterns = [
    path('', views.DashboardView.as_view(), name='dashboard'),
    path('students/', views.StudentListView.as_view(), name='list'),
    path('students/add/', views.StudentCreateView.as_view(), name='create'),
    path('students/<int:pk>/', views.StudentDetailView.as_view(), name='detail'),
    path('students/<int:pk>/edit/', views.StudentUpdateView.as_view(), name='update'),
    path('students/<int:pk>/delete/', views.StudentDeleteView.as_view(), name='delete'),
]
