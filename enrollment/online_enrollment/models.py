from django.db import models

class Student(models.Model):
    student_id = models.CharField(max_length=50)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField()
    date_of_birth = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.student_id,  self.first_name,  self.last_name,  self.email,  self.date_of_birth}"
    

class Student_Subject(models.Model):
    subject_id = models.CharField(max_length=50)
    semester = models.IntegerField()
    units = models.IntegerField()
    subject_description = models.CharField(max_length=50)
    subject_date_time = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.subject_id, self.semester, self.units, self.subject_description, self.subject_date_time}"
    
    
class Student_Schedule(models.Model):
    department_id = models.CharField(max_length=50)
    units = models.CharField(max_length=50)
    day_of_week = models.CharField(max_length=50)
    start_time = models.CharField(max_length=50)
    end_time = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.department_id, self.units, self.day_of_week, self.start_time, self.end_time}"


class Department(models.Model):
    department_id = models.CharField(max_length=50)
    head_instructor_id= models.CharField(max_length=50)
    email = models.CharField(max_length=50)
    office_location = models.CharField(max_length=50)
    department_name = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.department_name, self.department_id, self.head_instructor_id, self.email, self.office_location}"


class Payment(models.Model):
    payment_id = models.CharField(max_length=50)
    student_id = models.CharField(max_length=50)
    subject_id = models.CharField(max_length=50)
    amount = models.CharField(max_length=50)
    payment_date = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.student_id, self.payment_id, self.subject_id, self.amount, self.payment_date }"



