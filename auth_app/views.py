from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout,update_session_auth_hash
from django.contrib.auth.forms import AuthenticationForm,PasswordChangeForm,SetPasswordForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .import forms

# Create your views here.
def register(request):
    if request.method =="POST":
        form = forms.UsersForms(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,"Register Ssuccessfully!!")
            return redirect("home")
    else:
        form=forms.UsersForms()
    return render(request,'register.html',{"form":form})
@login_required
def profile(request):
    return render(request,'profiles.html')

def login_user(request):
    if request.method == 'POST':
        form = AuthenticationForm(request,request.POST)
        if form.is_valid():
            user_name = form.cleaned_data['username']
            user_pass = form.cleaned_data['password']
            user =authenticate(username=user_name,password=user_pass)
            if user is not None:
                messages.success(request,'Loging Successfully!!')
                login(request,user)
                return redirect('profile')
            else:
                messages.warning(request,"Loging Informations Incorrect!!")
                return redirect('register')
    else:
        form = AuthenticationForm()
    return render(request,'register.html',{'form':form})
@login_required   
def user_logout(request):
    logout(request)
    return redirect('login_user')


def pass_change(request):
    if request.user.is_authenticated:
        if request.method =='POST':
            form = PasswordChangeForm(user=request.user,data=request.POST)
            if form.is_valid():
                form.save()
                update_session_auth_hash(request,form.user)
                messages.success(request,"Password Change Successfully!!")
                return redirect('profile')
        else:
            form = PasswordChangeForm(user=request.user)
            return render(request,'register.html',{'form':form})
    
def pass_change_2(request):
    if request.user.is_authenticated:
        if request.method == 'POST':
            form =SetPasswordForm(user=request.user, data=request.POST)
            if form.is_valid():
                form.save()
                update_session_auth_hash(request,request.user)
                messages.success(request,'Password Updated Successfully!!')
                return redirect('profile')
        else:
            form =SetPasswordForm(user=request.user,data=request.POST)
            return render(request,'register.html',{"form":form})
    
    

