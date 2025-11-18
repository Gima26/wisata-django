from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import check_password
from panneladmin.models import Admin, Pengelola

def login_view(request):
    if request.method == "POST":
        email = request.POST['email'].strip()
        password = request.POST['password'].strip()

        # Cek Admin
        admin_user = Admin.objects.filter(email=email).first()
        if admin_user and check_password(password, admin_user.password):
            request.session['user_id'] = admin_user.id
            request.session['user_nama'] = admin_user.nama
            request.session['role'] = 'admin'
            return redirect('paneladmin')

        # Cek Pengelola
        pengelola_user = Pengelola.objects.filter(email=email).first()
        if pengelola_user and check_password(password, pengelola_user.password):
            request.session['user_id'] = pengelola_user.id_pengelola
            request.session['user_nama'] = pengelola_user.nama
            request.session['role'] = 'pengelola'
            return redirect('panelpengelola')

        messages.error(request, "Email atau password salah!")

    return render(request, 'login.html')
