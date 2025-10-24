from django.urls import path
from adminpanel.views import admin_login,admin_logout,admin_dashboard,register_users,edit_users,delete_users,reset_password

urlpatterns = [
    path('adminlogin/',admin_login,name='admin_login'),
    path('admindashboard/',admin_dashboard,name='admin_dashboard'),
    path('adminlogout/',admin_logout,name='admin_logout'),
    path('registerusers/',register_users,name='register_users'),
    path('editusers/<int:user_id>',edit_users,name = 'edit_users'),
    path('deleteusers/<int:user_id>',delete_users,name = 'delete_users'),
    path('reset_password/<int:user_id>',reset_password,name = 'reset_password'),
]
