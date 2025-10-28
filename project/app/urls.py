from django.urls import path
from .views import notification,addstudent,userlist,userform,GetUser,signin,getrecords

urlpatterns = [
    path('app/',notification),
    path('addstudent/',addstudent),
    path('user/',userlist),
    path('form/',userform),
    path('Getuser/',GetUser,name = 'getuser'),
    path('signin/',signin),
    path('getrecords/<int:id>',getrecords,name='getrecords')

]
