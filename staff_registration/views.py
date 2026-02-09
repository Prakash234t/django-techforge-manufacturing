from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from .forms import CustomerRegistrationForm, CustomerLoginForm
from .models import Staff
from django.contrib.auth import login, logout, authenticate
from django.http import HttpResponseForbidden
from django.contrib.auth.decorators import login_required

ADMIN_SESSION_KEY = "ADMIN_LOGGED_IN"


def customer_register(request):
    if request.method == 'POST':
        form = CustomerRegistrationForm(request.POST)
        if form.is_valid():
            role = form.cleaned_data['role']

            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                password=form.cleaned_data['password']
            )

            if role == "admin":
                user.is_staff = True
                user.is_superuser = True
            elif role == "staff":
                user.is_staff = True

            user.save()

            Staff.objects.create(
                user=user,
                name=form.cleaned_data['name'],
                email=form.cleaned_data['email'],
                phone=form.cleaned_data['phone'],
                address=form.cleaned_data['address'],
                role=role
            )

            return redirect('staff_list')

    else:
        form = CustomerRegistrationForm()

    return render(request, 'accounts/staff_create.html', {'form': form})
@login_required(login_url='login')
def customer_list(request):
    if not request.user.is_staff:
        return HttpResponseForbidden("Access denied")

    staffs = Staff.objects.all()
    return render(request, 'accounts/staff_list.html', {
        'staffs': staffs,
        'is_admin': request.user.is_superuser
    })

def customer_update(request, pk):
    staff = get_object_or_404(Staff, pk=pk)
    user = staff.user

    if request.method == 'POST':
        form = CustomerRegistrationForm(request.POST, instance=staff)
        if form.is_valid():
            if Staff.objects.exclude(pk=staff.pk).filter(email=form.cleaned_data['email']).exists():
                form.add_error('email', 'This email is already registered.')
            else:
                user.username = form.cleaned_data['username']
                if form.cleaned_data['password']:
                    user.set_password(form.cleaned_data['password'])
                user.save()

                staff.name = form.cleaned_data['name']
                staff.email = form.cleaned_data['email']
                staff.phone = form.cleaned_data['phone']
                staff.address = form.cleaned_data['address']
                staff.role = form.cleaned_data['role']
                staff.save()

                return redirect('staff_list')
    else:
        form = CustomerRegistrationForm(initial={
            'username': user.username,
            'password': '',
            'name': staff.name,
            'email': staff.email,
            'phone': staff.phone,
            'address': staff.address,
            'role': staff.role
        })

    return render(request, 'accounts/staff_update.html', {'form': form})

def customer_delete(request, pk):
    staff = get_object_or_404(Staff, pk=pk)
    if request.method == 'POST':
        staff.user.delete()  # cascades to Staff
        return redirect('staff_list')
    return render(request, 'accounts/staff_delete.html', {'customer': staff})

def customer_login(request):
    if request.method == 'POST':
        form = CustomerLoginForm(request.POST)
        if form.is_valid():
            user = authenticate(
                username=form.cleaned_data['username'],
                password=form.cleaned_data['password']
            )

            if user:
                login(request, user)

                staff = getattr(user, 'staff', None)
                request.session[ADMIN_SESSION_KEY] = (
                    user.is_superuser or
                    (staff and staff.role in ['admin', 'staff'])
                )

                return redirect('staff_list')

            form.add_error(None, "Invalid username or password")
    else:
        form = CustomerLoginForm()

    return render(request, 'accounts/staff_login.html', {'form': form})

def customer_logout(request):
    logout(request)
    request.session.flush()
    return redirect('login')



