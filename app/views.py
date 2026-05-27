from django.shortcuts import render,redirect
from .models import CustomUser
from .models import Teacher,Student
from django.contrib import messages
from django.contrib.auth import login,authenticate
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import auth
from django.db.models import Q
from django.contrib.auth.hashers import check_password
import random

def Homepg(request):
    return render(request,'Homepg.html')

def teacherSignup(request):
    return render(request,'teacherSignup.html')

def studentSignup(request):
    return render(request,'studentSignup.html')

def loginpg(request):
    return render(request,'Loginpg.html')

def login1(request):
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']
        user=authenticate(username=username,password=password)

        if user is not None:
            if user.user_type=='1':
                login(request,user)
                return redirect('adminPanel')
            elif user.user_type=='2':
                login(request,user)
                return redirect('teacherPanel')
            elif user.user_type=='3':
                login(request,user)
                return redirect('studentPanel')
        else:
            messages.info(request,"Invalid username or password")
            return redirect('loginpg')

def add_teacher(request):
    if request.method=='POST':
        firstname=request.POST['fname']
        lastname=request.POST['lname']
        username=request.POST['uname']
        age=request.POST['age']
        email=request.POST['mail']
        contact=request.POST['phone']
        user_type=request.POST['text']
        cou=request.POST['course'] 
        image=request.FILES.get('img')
       
        if CustomUser.objects.filter(username=username).exists():
            messages.success(request,'Username already exists.')
            return redirect('teacherSignup')
        
        if CustomUser.objects.filter(email=email).exists():
            messages.success(request,'Email already exists.')
            return redirect('teacherSignup')

        if Teacher.objects.filter(Phone_number=contact).exists():
            messages.success(request,'Phone_no already exists.')
            return redirect('teacherSignup')

        if not contact.isdigit() or len(contact) != 10:
            messages.error(request, 'Phone number must be 10 Digits')
            return redirect('teacherSignup')

        if not email.endswith('.com'):
            messages.success(request,'Invalid email')
            return redirect('teacherSignup')
      
        user = CustomUser.objects.create_user(
            username=username,
            first_name=firstname,
            last_name=lastname,
            email=email,
            user_type=user_type
        )
        user.save()
        
        teacher = Teacher(
            user=user,
            course=cou,
            Age=age,
            Phone_number=contact,
            Image=image
        )
        teacher.save()
        messages.success(request,'Registration Successful! Please wait for admin approval.')
        return redirect('loginpg')

    return redirect ('loginpg')

def add_student(request):
    if request.method=='POST':
        firstname=request.POST['fname']
        lastname=request.POST['lname']
        username=request.POST['uname']
        age=request.POST['age']
        email=request.POST['mail']
        contact=request.POST['phone']
        user_type=request.POST['text']
        cou=request.POST['course'] 
        image=request.FILES.get('img')


        if CustomUser.objects.filter(username=username).exists():
            messages.success(request,'Username already exists.')
            return redirect('studentSignup')

        if CustomUser.objects.filter(email=email).exists():
            messages.success(request,'Email already exists.')
            return redirect('studentSignup')

        if Student.objects.filter(Phone_number=contact).exists():
            messages.success(request,'Phone_no already exists.')
            return redirect('teacherSignup')

        if not contact.isdigit() or len(contact) != 10:
            messages.error(request, 'Phone number must be 10 Digits')
            return redirect('teacherSignup')

        if not email.endswith('.com'):
            messages.success(request,'Invalid email')
            return redirect('studentSignup')

        user = CustomUser.objects.create_user(
            username=username,
            first_name=firstname,
            last_name=lastname,
            email=email,
            user_type=user_type
        )
        user.save()
        
        student = Student(
            user=user,
            course=cou,
            Age=age,
            Phone_number=contact,
            Image=image
        )
        student.save()
        messages.success(request,'Registration Successful! Please wait for admin approval.')
        return redirect('loginpg')

    return redirect('loginpg')

def adminPanel(request):
    unapproved_count=CustomUser.objects.filter(status=0).count()
    count=unapproved_count-1
    return render(request,'adminPanel.html',{'unapproved_count':count})

def approvedisapprove(request):
    users = CustomUser.objects.filter(~Q(user_type="1"))
    unapproved_count = CustomUser.objects.filter(status=0).count()
    count=unapproved_count-1
    print(count)
    return render(request,'approvedisapprove.html',{'user_data':users,'unapproved_count':count})

def approve(request,k):
    usr = CustomUser.objects.get(id=k)
    usr.status = 1
    usr.save()

    if usr.user_type == '2':
        tea = Teacher.objects.get(user=k)
        password = str(random.randint(100000,999999))
        print(password)
        usr.set_password(password)
        usr.save()

        send_mail(
            'Admin approved',
            f'Username:{usr.username}\nPassword: {password}',
            settings.EMAIL_HOST_USER,
            [usr.email]
        )
        messages.info(request, 'Teacher approved.')
    elif usr.user_type == '3':
        stu = Student.objects.get(user=k)
        password = str(random.randint(100000,999999))
        usr.set_password(password)
        usr.save()

        send_mail(
            'Admin approved',
            f'Username:{usr.username}\nPassword: {password}',
            settings.EMAIL_HOST_USER,
            [usr.email]
        )
        message.info(request,'Student approved.')
    return redirect('approvedisapprove')

def disapprove(request,k):
    usr = CustomUser.objects.get(id=k)
    if usr.user_type == '2':
        Teacher.objects.filter(user=k).delete()
    elif usr.user_type == '3':
        Student.objects.filter(user=k).delete()

    usr.delete()

    messages.info(request,'User disapproved')
    return redirect('approvedisapprove')

def teacherPanel(request):
    return render(request,'teacherPanel.html')

def studentPanel(request):
    return render(request,'studentPanel.html')

def resetPass(request):
    return render(request,'resetPass.html')

def reset(request):
    if request.method=='POST':
        current_pwd = request.POST['current_password']
        pas = request.POST['new_password']
        cpass = request.POST['confirm_password']
        usr = request.user.id
        tsr = CustomUser.objects.get(id=usr)

        if not check_password(current_pwd,tsr.password):
            messages.error(request,'Current password is incorrect')
            return redirect('resetPass')
        if pas == cpass:
            if len(pas) < 6 or not any(char.isupper() for char in pas) \
                or not any(char.isdigit() for char in pas) \
                or not any(char in '!@#$%^&*()_+-=[];:,.<>?/~' for char in pas):
                messages.error(request,'Password must be at least 6 characters long and contain at least contain one number and symbol')
                return redirect('resetPass')

            else:

                tsr.password=pas
                tsr.set_password(pas)
                tsr.save()
                messages.info(request,'Password changed')
                return redirect('loginpg')

        else:
            messages.info(request,'New password and confirm password do not match')
            return redirect('resetPass')