from django import forms
from .models import production_order

class ProductionOrderForm(forms.ModelForm):
    class Meta:
        model = production_order
        fields = ['order_id','part', 'quantity', 'start_date', 'end_date', 'machine', 'worker']
        widgets = {
            'part': forms.Select(attrs={'class': 'form-select'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control'}),
            'start_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'end_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'machine': forms.Select(attrs={'class': 'form-select'}),
            'worker': forms.Select(attrs={'class': 'form-select'}),
        }
