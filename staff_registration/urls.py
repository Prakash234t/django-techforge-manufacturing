from django.urls import path
from . import views


urlpatterns = [
    path('register/', views.customer_register, name='register'),
    path('customers/login/', views.customer_login, name='login'),
    path('accounts/logout/', views.customer_logout, name='logout'),
   
    # CRUD
    path('customers/', views.customer_list, name='staff_list'),
    path('customers/update/<int:pk>/', views.customer_update, name='staff_update'),
    path('customers/delete/<int:pk>/', views.customer_delete, name='staff_delete'),
]
