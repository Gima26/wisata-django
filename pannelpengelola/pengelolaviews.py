from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from panneladmin.models import Pengelola
from django.contrib.auth.hashers import make_password

def simpan_pengelola(request):
    """
    Tambah pengelola baru via AJAX
    """
    if request.method == 'POST':
        nama = request.POST.get('nama')
        email = request.POST.get('email')
        password = request.POST.get('password')
        status = request.POST.get('status', 'aktif')

        errors = {}
        if not nama:
            errors['nama'] = ['Nama harus diisi.']
        if not email:
            errors['email'] = ['Email harus diisi.']
        elif Pengelola.objects.filter(email=email).exists():
            errors['email'] = ['Email sudah terdaftar.']
        if not password:
            errors['password'] = ['Password harus diisi.']

        if errors:
            return JsonResponse({'success': False, 'errors': errors})

        pengelola = Pengelola.objects.create(
            nama=nama,
            email=email,
            password=make_password(password),
            status=status
        )

        return JsonResponse({
            'success': True,
            'pengelola': {
                'id': pengelola.id_pengelola,
                'nama': pengelola.nama,
                'email': pengelola.email,
                'status': pengelola.status
            }
        })

    return JsonResponse({'success': False, 'errors': 'Invalid request'})


def edit_pengelola(request):
    """
    Edit pengelola via AJAX
    """
    if request.method == 'POST':
        id_pengelola = request.POST.get('id')
        pengelola = get_object_or_404(Pengelola, id_pengelola=id_pengelola)

        nama = request.POST.get('nama')
        email = request.POST.get('email')
        password = request.POST.get('password')
        status = request.POST.get('status', 'aktif')

        errors = {}
        if not nama:
            errors['nama'] = ['Nama harus diisi.']
        if not email:
            errors['email'] = ['Email harus diisi.']
        elif Pengelola.objects.filter(email=email).exclude(id_pengelola=pengelola.id_pengelola).exists():
            errors['email'] = ['Email sudah terdaftar.']

        if errors:
            return JsonResponse({'success': False, 'errors': errors})

        pengelola.nama = nama
        pengelola.email = email
        pengelola.status = status
        if password:
            pengelola.password = make_password(password)
        pengelola.save()

        return JsonResponse({
            'success': True,
            'pengelola': {
                'id': pengelola.id_pengelola,
                'nama': pengelola.nama,
                'email': pengelola.email,
                'status': pengelola.status,
                'status_display': pengelola.get_status_display()
            }
        })

    return JsonResponse({'success': False, 'errors': 'Invalid request'})


@csrf_exempt
def hapus_pengelola(request, id):
    """
    Hapus pengelola via AJAX
    """
    if request.method == 'POST':
        pengelola = get_object_or_404(Pengelola, id_pengelola=id)
        pengelola.delete()
        return JsonResponse({'success': True})

    return JsonResponse({'success': False, 'errors': 'Invalid request'})
