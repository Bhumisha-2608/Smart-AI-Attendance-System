from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('register/', views.register_page, name='register_page'),
    path('mark-attendance-view/', views.mark_page, name='mark_page'),
    path('add-student/', views.add_student, name='add_student'),
    path('export-excel/', views.export_attendance_excel, name='export_excel'), # Add this line
    
    # API Endpoints
    path('start-capture/', views.start_capture, name='start_capture'),
    path('start-recognition/', views.start_recognition, name='start_recognition'),
    path('mark-attendance/', views.mark_attendance, name='mark_attendance'),
]