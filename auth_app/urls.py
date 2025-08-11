from django.urls import path
from .views import register,profile,login_user,user_logout,pass_change,pass_change_2
urlpatterns = [
    
    path('register', register,name='register'),
    path('profile', profile,name='profile'),
    path('loging', login_user,name='login_user'),
    path('logout', user_logout,name='user_logout'),
    path('password/change', pass_change,name='pass_change'),
    path('password/change/v/2', pass_change_2,name='pass_change_2'),
]
