from django.urls import path,include
from .import views
 

urlpatterns = [
    path('',views.Homepg,name='Homepg'),
    path('TeacherSignup',views.teacherSignup,name='teacherSignup'),
    path('studentSignup',views.studentSignup,name='studentSignup'),
    path('loginpg',views.loginpg,name='loginpg'),
    path('login1',views.login1,name='login1'),
    path('add_teacher',views.add_teacher,name='add_teacher'),
    path('add_student',views.add_student,name='add_student'),
    path('adminPanel',views.adminPanel,name='adminPanel'),
    path('approvedisapprove',views.approvedisapprove,name='approvedisapprove'),
    path('approve/<int:k>',views.approve,name='approve'),
    path('disapprove/<int:k>',views.disapprove,name='disapprove'),
    path('teacherPanel',views.teacherPanel,name='teacherPanel'),
    path('studentPanel',views.studentPanel,name='studentPanel'),
    path('resetPass',views.resetPass,name='resetPass'),
    path('reset',views.reset,name='reset')
]
