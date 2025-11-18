from django.shortcuts import redirect
from functools import wraps

def login_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if 'user_nama' in request.session:  # cek session login manual
            return view_func(request, *args, **kwargs)
        else:
            return redirect('/login/')  # redirect ke halaman login
    return wrapper
