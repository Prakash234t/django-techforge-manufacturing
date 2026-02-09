from django.shortcuts import render
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import production_order   # <-- adjust model name if different
from .forms import ProductionOrderForm  # <-- adjust form name if different

class ProductionOrderListView(ListView):
    model = production_order
    template_name = 'production_order/order_list.html'
    context_object_name = 'orders'


class ProductionOrderCreateView(CreateView):
    model = production_order
    form_class = ProductionOrderForm
    template_name = 'production_order/order_form.html'
    success_url = reverse_lazy('order_list')


class ProductionOrderUpdateView(UpdateView):
    model = production_order
    form_class = ProductionOrderForm
    template_name = 'production_order/order_form.html'
    success_url = reverse_lazy('order_list')


class ProductionOrderDeleteView(DeleteView):
    model = production_order
    
    success_url = reverse_lazy('order_list')
