from django.urls import path
from . import views

urlpatterns = [
   

    # Add this line for dashboard
    path('dashboard/', views.dashboard_view, name='dashboard_view'),
]
