from django.urls import path
from worker import views

urlpatterns = [
    path('', views.worker_list, name='worker_list'),
    path('new/', views.worker_create, name='worker_create'),
    path('<int:id>/edit/', views.worker_update, name='worker_update'),
    path('<int:id>/delete/', views.worker_delete, name='worker_delete'),
]
