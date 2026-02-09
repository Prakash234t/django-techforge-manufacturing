from django.urls import path
from . import views

urlpatterns = [
    path('', views.part_list, name='part_list'),
    path('create/', views.part_create, name='part_create'),
    path('<int:pk>/update/', views.part_update, name='part_update'),
    path('<int:pk>/delete/', views.part_delete, name='part_delete'),
]
