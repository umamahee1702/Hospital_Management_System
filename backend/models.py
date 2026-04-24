from django.db import models

# Create your models here.
class Login(models.Model):
    m_user_name=models.CharField(max_length=50,null=True)
    m_emp_role=models.CharField(max_length=50,null=True)
    entry_time=models.DateTimeField(auto_now_add=True)

class Emp_details(models.Model):
    m_emp_name=models.CharField(max_length=50,null=True)
    m_emp_pwd=models.CharField(max_length=50,null=True)
    m_emp_role=models.CharField(max_length=50,null=True)

class Patient_details(models.Model):
    m_patient_name=models.CharField(max_length=50,null=True)
    m_issue=models.CharField(max_length=100,null=True)
    entry_time=models.DateTimeField(auto_now_add=True)
    status=models.BooleanField(default=False)
