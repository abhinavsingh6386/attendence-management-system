from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("students/", views.students, name="students"),
    path("students/delete/<int:student_id>/", views.delete_student, name="delete_student"),
    path("subjects/", views.subjects, name="subjects"),
    path("attendance/mark/", views.mark_attendance, name="mark_attendance"),
    path("reports/", views.reports, name="reports"),
]
