from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login,logout
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.views.decorators.cache import cache_control


@login_required(login_url='/login/')
@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def dashboard(request):
    return render(request,'dashboard.html')

    
def login_user(request):
    if request.method == 'POST':
        form = AuthenticationForm(data = request.POST)
        if form.is_valid():
            login(request,form.get_user())
            return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request,'login.html',{'form':form})

def register_user(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            login(request,form.save())
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    return render(request,'register.html',{'form':form})


def logout_user(request):
    if request.method == 'POST':
        logout(request)
        return redirect('login_user')