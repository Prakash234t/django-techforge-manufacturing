from django.urls import path
from production_order import views

urlpatterns = [
    path('', views.ProductionOrderListView.as_view(), name='order_list'),
    path('new/', views.ProductionOrderCreateView.as_view(), name='order_create'),
    path('edit/<int:pk>/', views.ProductionOrderUpdateView.as_view(), name='order_update'),
    path('delete/<int:pk>/', views.ProductionOrderDeleteView.as_view(), name='order_delete'),
]
