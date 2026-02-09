from django.shortcuts import render,redirect,get_object_or_404
from .models import part
from .forms import partform
# Create your views here.
def part_list(request):
    parts=part.objects.all()
    
     
    return render(request,'part/part_list.html',{'parts':parts})
def part_create(request):
    if request.method == 'POST':
        form = partform(request.POST)
        if form.is_valid():
            form.save()
            return redirect('part_list')
    else:
        form = partform()
    return render(request, 'part/part_form.html', {'form': form})

from django.shortcuts import render, get_object_or_404, redirect

from .models import part # <-- import your model from .forms import PartForm # <-- import your form

def part_update(request, pk):
    part_instance = get_object_or_404(part, pk=pk)

    if request.method == "POST":
        form =  partform(request.POST, instance=part_instance)
        if form.is_valid():
            form.save()
            return redirect('part_list')   # redirect back to list after update
    else:
        form = partform(instance=part_instance)

    return render(request, 'part/part_form.html', {'form': form})

def part_delete(request, pk):
    part_instance = part.objects.get(part_id=pk)
    part_instance.delete()
    return redirect('part_list')

    
