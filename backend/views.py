from django.shortcuts import render,redirect
from backend.models import Login,Emp_details,Patient_details

# Create your views here.
def index(request):
    return render(request,'index.html')

def login(request):
    #Get form values
    if request.method=="POST":
        view_user=request.POST.get("username")
        view_password=request.POST.get("password")
        view_role=request.POST.get("role").lower()
        if not view_user or not view_password:
            return render(request,"login.html")
        try:
            emp_verify=Emp_details.objects.get(m_emp_name=view_user, m_emp_pwd=view_password,m_emp_role__iexact=view_role)
        except Emp_details.DoesNotExist:
            return render(request,"login.html")
        Login.objects.create(m_user_name=view_user,m_emp_role=view_role)
        if view_role=="admin":
            return redirect("Admin")
        elif view_role=="doctor":
            return redirect("doctor_page")
        elif view_role=="patient":
            return redirect("Patient")
        return render(request,"login.html")
    return render(request,"login.html")

def emp_reg(request):
    if request.method=="POST":
        view_emp_name=request.POST.get("emp_name")
        view_emp_pwd=request.POST.get("emp_pwd")
        view_emp_role=request.POST.get("emp_role")

        obj=Emp_details()
        obj.m_emp_name=view_emp_name
        obj.m_emp_pwd=view_emp_pwd
        obj.m_emp_role=view_emp_role
        obj.save()    
        details=Emp_details.objects.all()
        return redirect('Login_page')
    return render(request,'emp_reg.html')

def admin(request):
    return render(request,'admin.html')

def patient(request):
    s=Patient_details.objects.all()
    return render(request,'patient.html',{"data":s})

def insert_issue(request):
    if request.method=="POST":
        name=request.POST.get("patient_name")
        issue=request.POST.get("description")

        Patient_details.objects.create(
            m_patient_name=name,
            m_issue=issue  
        )
        return render(request,"issue_list.html")
    return render(request,"issue_list.html")

def reject(request,id):
    data=Patient_details.objects.get(id=id)
    data.delete()
    return redirect('doctor_page')

def accept(request,id):
    data=Patient_details.objects.get(id=id)
    data.status= True
    data.save()
    return redirect('doctor_page')

def doctor(request):
    s=Patient_details.objects.all()
    return render(request,'doctor.html',{"data":s})