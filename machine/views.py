from django.shortcuts import render
from .models import machine
from django.views.generic import ListView,CreateView,UpdateView,DeleteView
from django.urls import  reverse_lazy
from .forms  import machineform
class machineListView(ListView):
    model=machine
    template_name='machine/machine_list.html'
    context_object_name='machines'
    
class machineCreateView(CreateView):
    model=machine
    form_class=machineform
    template_name='machine/machine_form.html'
    
    success_url= reverse_lazy('machine_list')
class machineCreateupdate(UpdateView):
    model=machine
    form_class=machineform
    template_name='machine/machine_form.html'
    
    success_url= reverse_lazy('machine_list')
class machineCreatedelete(DeleteView):
    model=machine
    
    
    success_url= reverse_lazy('machine_list')


