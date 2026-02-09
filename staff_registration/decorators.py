from django.shortcuts import redirect

def role_required(allowed_roles=[]):
    def decorator(view_func):
        def wrapper(request, *args, **kwargs):
            if request.user.is_superuser:
                return view_func(request, *args, **kwargs)

            if not hasattr(request.user, 'staff'):
                return redirect('no_permission')

            if request.user.staff.role not in allowed_roles:
                return redirect('no_permission')

            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator

