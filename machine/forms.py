from django import forms
from .models import machine

class machineform(forms.ModelForm):
    class Meta:
        model=machine
        fields=['machine_name','type','status']
        widgets={
               'machine_name' : forms.TextInput(attrs={'class' :'form-control'}),
               'type': forms.TextInput(attrs={'class' :'form-control'}),
               'status' : forms.Select(attrs={'class' :'form-select'}),
               
          }