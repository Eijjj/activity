from django.contrib import admin
from .models import Student, Student_Subject, Student_Schedule, Department, Payment


admin.site.register(Student)
admin.site.register(Student_Subject)
admin.site.register(Student_Schedule)
admin.site.register(Department)
admin.site.register(Payment)

# Register your models here.
