from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm,UserCreationForm,SetPasswordForm
from django.contrib.auth.models import User
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.views.decorators.cache import cache_control
from django.contrib.auth.decorators import login_required
from .forms import customuserchangeform

# Create your views here.
def admin_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            if user.is_staff:
                login(request, user)
                return redirect('admin_dashboard')
            else:
                messages.error(request, "Not authorized")
    else:
        form = AuthenticationForm()
    return render(request, 'adminlogin.html', {'form': form})

@staff_member_required(login_url='/adminlogin/')
@cache_control(no_cache = True,must_revalidate = True,no_store = True)
def admin_dashboard(request):
    users = User.objects.all()
    return render(request, 'admindashboard.html',{'users': users})

def admin_logout(request):
    logout(request)
    return redirect('admin_login')

@staff_member_required(login_url='/adminlogin/')
@cache_control(no_cache = True,must_revalidate = True,no_store = True)
def register_users(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('admin_dashboard')
    else:
        form = UserCreationForm()
    return render(request,'registerusers.html',{'form':form})

@staff_member_required(login_url='/adminlogin/')
def edit_users(request,user_id):
    user = get_object_or_404(User,id=user_id)
    if request.method == 'POST':
        form = customuserchangeform(request.POST,instance=user)
        if form.is_valid():
            form.save()
            messages.success(request,'User Updated Successfully')
            return redirect('admin_dashboard')
    else:
        form = customuserchangeform(instance=user)
    return render(request,'editusers.html',{'form':form,'user_obj':user})

@staff_member_required(login_url='/adminlogin/')
def delete_users(request, user_id):
    user = get_object_or_404(User, id=user_id)
    if request.method == 'POST':
        user.delete()
        messages.success(request, 'User deleted successfully.')
        return redirect('admin_dashboard')  
    # return render(request, 'delete_users.html', {'user_obj': user})

@staff_member_required(login_url='/adminlogin/')
def reset_password(request, user_id):
    user = get_object_or_404(User, id=user_id)
    if request.method == 'POST':
        form = SetPasswordForm(user, request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Password reset successfully.")
            return redirect('admin_dashboard')
    else:
        form = SetPasswordForm(user)
    return render(request,'reset_password.html',{'form':form,'user_obj':user})