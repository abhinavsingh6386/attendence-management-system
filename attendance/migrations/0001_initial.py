from django.db import migrations, models
import django.db.models.deletion


def pk():
    return models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")


class Migration(migrations.Migration):
    initial = True
    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Student",
            fields=[
                ("id", pk()),
                ("roll_number", models.CharField(max_length=30, unique=True)),
                ("name", models.CharField(max_length=100)),
                ("department", models.CharField(blank=True, max_length=100)),
                ("semester", models.CharField(blank=True, max_length=20)),
                ("contact", models.CharField(blank=True, max_length=20)),
            ],
            options={"ordering": ["roll_number"]},
        ),
        migrations.CreateModel(
            name="Faculty",
            fields=[
                ("id", pk()),
                ("name", models.CharField(max_length=100)),
                ("department", models.CharField(blank=True, max_length=100)),
                ("designation", models.CharField(blank=True, max_length=100)),
                ("contact", models.CharField(blank=True, max_length=20)),
            ],
        ),
        migrations.CreateModel(
            name="Subject",
            fields=[
                ("id", pk()),
                ("code", models.CharField(max_length=20, unique=True)),
                ("name", models.CharField(max_length=100)),
                ("faculty", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to="attendance.faculty")),
            ],
            options={"ordering": ["name"]},
        ),
        migrations.CreateModel(
            name="Attendance",
            fields=[
                ("id", pk()),
                ("date", models.DateField()),
                ("status", models.CharField(choices=[("P", "Present"), ("A", "Absent")], max_length=1)),
                ("marked_by", models.CharField(blank=True, max_length=150)),
                ("student", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to="attendance.student")),
                ("subject", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to="attendance.subject")),
            ],
            options={"ordering": ["-date", "student__roll_number"]},
        ),
        migrations.AddConstraint(
            model_name="attendance",
            constraint=models.UniqueConstraint(fields=("student", "subject", "date"), name="unique_student_subject_date"),
        ),
    ]
