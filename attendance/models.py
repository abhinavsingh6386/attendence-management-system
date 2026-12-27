from django.db import models

class Student(models.Model):
    roll_number = models.CharField(max_length=30, unique=True)
    name = models.CharField(max_length=100)
    department = models.CharField(max_length=100, blank=True)
    semester = models.CharField(max_length=20, blank=True)
    contact = models.CharField(max_length=20, blank=True)

    class Meta:
        ordering = ["roll_number"]

    def __str__(self):
        return f"{self.roll_number} - {self.name}"

class Faculty(models.Model):
    name = models.CharField(max_length=100)
    department = models.CharField(max_length=100, blank=True)
    designation = models.CharField(max_length=100, blank=True)
    contact = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return self.name

class Subject(models.Model):
    code = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    faculty = models.ForeignKey(Faculty, on_delete=models.SET_NULL, null=True, blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return f"{self.code} - {self.name}"

class Attendance(models.Model):
    PRESENT = "P"
    ABSENT = "A"
    STATUS_CHOICES = [(PRESENT, "Present"), (ABSENT, "Absent")]
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    date = models.DateField()
    status = models.CharField(max_length=1, choices=STATUS_CHOICES)
    marked_by = models.CharField(max_length=150, blank=True)

    class Meta:
        ordering = ["-date", "student__roll_number"]
        constraints = [
            models.UniqueConstraint(fields=["student", "subject", "date"], name="unique_student_subject_date")
        ]

    def __str__(self):
        return f"{self.student} | {self.subject} | {self.date} | {self.status}"
