from django.urls import path
from userpanel.views import login_user,register_user,dashboard,logout_user

urlpatterns = [
    path('login/',login_user,name='login_user'),
    path('dashboard/',dashboard,name='dashboard'),
    path('register/',register_user,name='register_user'),
    path('logout/',logout_user,name='logout_user'),
]