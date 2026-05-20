from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import HttpResponse
from .models import Student, Attendance
import subprocess
import sys
import os
import openpyxl
from datetime import datetime

# Windows flags for process management
DETACHED_PROCESS = 0x00000008
CREATE_NEW_PROCESS_GROUP = 0x00000200

def dashboard(request):
    records = Attendance.objects.all().order_by('-timestamp')
    return render(request, 'index.html', {'attendances': records})

def register_page(request):
    return render(request, 'register.html')

def mark_page(request):
    return render(request, 'mark_attendance.html')

def run_python_script(script_name):
    script_path = os.path.join(os.getcwd(), script_name)
    return subprocess.Popen(
        [sys.executable, script_path],
        creationflags=DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP,
        close_fds=True
    )

@api_view(['GET'])
def start_capture(request):
    try:
        run_python_script('enroll_student.py')
        return Response({"status": "Camera Opening..."}, status=200)
    except Exception as e:
        return Response({"error": str(e)}, status=500)

@api_view(['GET'])
def start_recognition(request):
    try:
        run_python_script('smart_check_final.py')
        return Response({"status": "AI Scanner Starting..."}, status=200)
    except Exception as e:
        return Response({"error": str(e)}, status=500)

@api_view(['POST'])
def mark_attendance(request):
    roll_no = request.data.get('roll_number')
    try:
        student = Student.objects.get(roll_number=roll_no)
        Attendance.objects.create(student=student, status=True)
        return Response({"message": f"Attendance marked for {student.name}"}, status=200)
    except Student.DoesNotExist:
        return Response({"error": "Student not found"}, status=404)

def add_student(request):
    if request.method == "POST":
        name = request.POST.get('name')
        roll = request.POST.get('roll')
        Student.objects.update_or_create(roll_number=roll, defaults={'name': name})
        messages.success(request, f"Student {name} registered successfully!")
        return redirect('register_page')
    return redirect('dashboard')

# NEW: Excel Export Function
def export_attendance_excel(request):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Attendance Report"

    # Header Row
    headers = ['Roll Number', 'Student Name', 'Date', 'Time', 'Status']
    ws.append(headers)

    # Data Rows
    records = Attendance.objects.all().order_by('-timestamp')
    for record in records:
        date_str = record.timestamp.strftime('%Y-%m-%d')
        time_str = record.timestamp.strftime('%H:%M:%S')
        ws.append([record.student.roll_number, record.student.name, date_str, time_str, "Present"])

    # Response setup
    filename = f"Attendance_Report_{datetime.now().strftime('%Y%m%d_%H%M')}.xlsx"
    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = f'attachment; filename="{filename}"'
    wb.save(response)
    return response