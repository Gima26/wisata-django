from django.shortcuts import get_object_or_404
from django.http import JsonResponse
from django.contrib.auth.hashers import make_password
from .models import Admin

# Tambah Admin
def simpanadmin(request):
    if request.method == "POST":
        nama = request.POST.get('nama')
        email = request.POST.get('email')
        password = request.POST.get('password')
        errors = {}

        # Validasi nama
        if not nama or len(nama) < 3:
            errors['nama'] = ['Nama minimal 3 karakter']

        # Validasi email
        if not email:
            errors['email'] = ['Email wajib diisi']
        elif Admin.objects.filter(email=email).exists():
            errors['email'] = ['Email sudah terdaftar']

        # Validasi password
        if not password or len(password) < 6:
            errors['password'] = ['Password minimal 6 karakter']

        if errors:
            return JsonResponse({'success': False, 'errors': errors})

        admin = Admin.objects.create(
            nama=nama,
            email=email,
            password=make_password(password)
        )
        return JsonResponse({'success': True, 'admin': {'id': admin.id, 'nama': admin.nama, 'email': admin.email}})

    return JsonResponse({'success': False, 'errors': {'__all__': ['Metode request salah']}})


# Edit Admin
def edit_admin(request):
    if request.method == "POST":
        admin_id = request.POST.get('id')
        admin = get_object_or_404(Admin, id=admin_id)
        nama = request.POST.get('nama')
        email = request.POST.get('email')
        password = request.POST.get('password')

        errors = {}

        # Validasi nama
        if not nama or len(nama) < 3:
            errors['nama'] = ['Nama minimal 3 karakter']

        # Validasi email
        if not email:
            errors['email'] = ['Email wajib diisi']
        elif Admin.objects.filter(email=email).exclude(id=admin_id).exists():
            errors['email'] = ['Email sudah terdaftar']

        # Validasi password
        if password and len(password) < 6:
            errors['password'] = ['Password minimal 6 karakter']

        if errors:
            return JsonResponse({'success': False, 'errors': errors})

        admin.nama = nama
        admin.email = email
        if password:
            admin.password = make_password(password)
        admin.save()

        return JsonResponse({'success': True, 'admin': {'id': admin.id, 'nama': admin.nama, 'email': admin.email}})

    return JsonResponse({'success': False, 'errors': {'__all__': ['Metode request salah']}})


# Hapus Admin
def hapus_admin(request, id):
    if request.method == "POST":
        admin = get_object_or_404(Admin, id=id)
        admin.delete()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False, 'errors': {'__all__': ['Metode request salah']}})
