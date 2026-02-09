# from django import forms
# from .models import worker


# class workerform(forms.ModelForm):
#     class meta:
#         model=worker
#         fields=['worker_name','role','shift']
#         widgets={
#             'worker_name':forms.TextInput(attrs={'class' :'form-control'}),
#             'role':forms.TextInput(attrs={'class':'form-control'}),
#             'shift':forms.Select(attrs={'class' :'form-select'}),

#         }
from django import forms
from .models import worker

class workerform(forms.ModelForm):
    class Meta:
        model = worker
        fields = ['worker_name', 'role', 'shift']
        widgets = {
            'worker_name': forms.TextInput(attrs={'class': 'form-control'}),
            'role': forms.TextInput(attrs={'class': 'form-control'}),
            'shift': forms.Select(attrs={'class': 'form-select'})
        }

