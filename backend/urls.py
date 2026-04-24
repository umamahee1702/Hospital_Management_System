from django.urls import path
from backend.views import login,index,emp_reg,admin,patient,insert_issue,doctor,reject,accept
#from backend.views import emp_reg

urlpatterns = [
    path('',index,name='index'),
    path('login/', login,name='Login_page'),
    path('Emp_reg/',emp_reg,name='Emp_registration'),
    path('admin/',admin,name='Admin'),
    path('patient/',patient,name='Patient'),
    path('issue/',insert_issue,name='insert_issue'),
    path('doctor/',doctor,name='doctor_page'),
    path("reject/<int:id>",reject,name='reject'),
    path('accept/<int:id>',accept,name='accept'),
]