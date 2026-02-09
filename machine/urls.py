from django.urls import path
from machine import views

urlpatterns =[
       path('',views.machineListView.as_view(),name='machine_list'),
       path('new/',views.machineCreateView.as_view(),name='machine_create'),
       path('edit/<int:pk>',views.machineCreateupdate.as_view(),name='machine_update'),
       path('delete/<int:pk>',views.machineCreatedelete.as_view(),name='machine_delete')
]



