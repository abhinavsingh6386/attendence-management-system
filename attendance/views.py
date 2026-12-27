from datetime import date
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError
from django.db.models import Count, Q
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student, Subject, Attendance
from .forms import StudentForm, SubjectForm

@login_required
def dashboard(request):
    total_students = Student.objects.count()
    total_subjects = Subject.objects.count()
    total_records = Attendance.objects.count()
    present_count = Attendance.objects.filter(status="P").count()
    overall = round((present_count / total_records) * 100, 1) if total_records else 0
    recent = Attendance.objects.select_related("student", "subject")[:8]
    return render(request, "attendance/dashboard.html", {
        "total_students": total_students, "total_subjects": total_subjects,
        "total_records": total_records, "overall": overall, "recent": recent
    })

@login_required
def students(request):
    form = StudentForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Student added successfully.")
        return redirect("students")
    q = request.GET.get("q", "").strip()
    student_list = Student.objects.all()
    if q:
        student_list = student_list.filter(Q(name__icontains=q) | Q(roll_number__icontains=q))
    return render(request, "attendance/students.html", {"form": form, "students": student_list, "q": q})

@login_required
def delete_student(request, student_id):
    if request.method == "POST":
        get_object_or_404(Student, id=student_id).delete()
        messages.success(request, "Student deleted.")
    return redirect("students")

@login_required
def subjects(request):
    form = SubjectForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Subject added successfully.")
        return redirect("subjects")
    return render(request, "attendance/subjects.html", {"form": form, "subjects": Subject.objects.select_related("faculty")})

@login_required
def mark_attendance(request):
    subject_list = Subject.objects.all()
    selected_subject = request.GET.get("subject") or request.POST.get("subject")
    selected_date = request.GET.get("date") or request.POST.get("date") or date.today().isoformat()
    students_list = Student.objects.all()
    existing = {}
    if selected_subject:
        existing = {a.student_id: a.status for a in Attendance.objects.filter(subject_id=selected_subject, date=selected_date)}
    if request.method == "POST":
        subject = get_object_or_404(Subject, id=selected_subject)
        for student in students_list:
            status = request.POST.get(f"student_{student.id}", "A")
            try:
                Attendance.objects.update_or_create(
                    student=student, subject=subject, date=selected_date,
                    defaults={"status": status, "marked_by": request.user.username}
                )
            except IntegrityError:
                pass
        messages.success(request, "Attendance saved successfully.")
        return redirect(f"/attendance/mark/?subject={subject.id}&date={selected_date}")
    return render(request, "attendance/mark_attendance.html", {
        "subjects": subject_list, "students": students_list,
        "selected_subject": str(selected_subject or ""),
        "selected_date": selected_date, "existing": existing
    })

@login_required
def reports(request):
    subject_id = request.GET.get("subject", "")
    q = request.GET.get("q", "").strip()
    subject_list = Subject.objects.all()
    student_list = Student.objects.all()
    if q:
        student_list = student_list.filter(Q(name__icontains=q) | Q(roll_number__icontains=q))
    rows = []
    for student in student_list:
        records = Attendance.objects.filter(student=student)
        if subject_id:
            records = records.filter(subject_id=subject_id)
        total = records.count()
        present = records.filter(status="P").count()
        percent = round((present / total) * 100, 1) if total else 0
        rows.append({"student": student, "total": total, "present": present,
                     "absent": total-present, "percent": percent, "shortage": total > 0 and percent < 75})
    return render(request, "attendance/reports.html", {
        "subjects": subject_list, "rows": rows, "selected_subject": subject_id, "q": q
    })
