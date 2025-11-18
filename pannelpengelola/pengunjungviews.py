from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from panneladmin.models import Pengunjung
from django.core.exceptions import ValidationError

def simpan_pengunjung(request):
    if request.method == "POST":
        nama = request.POST.get("nama")
        email = request.POST.get("email")

        if Pengunjung.objects.filter(email=email).exists():
            return JsonResponse({'success': False, 'errors': {'email': ['Email sudah digunakan']}})

        try:
            p = Pengunjung(nama=nama, email=email)
            p.full_clean()  # Validasi model
            p.save()
            return JsonResponse({'success': True})
        except ValidationError as e:
            return JsonResponse({'success': False, 'errors': e.message_dict})

    return JsonResponse({'success': False})

# Edit pengunjung
def edit_pengunjung(request):
    if request.method == "POST":
        idp = request.POST.get("id_pengunjung")
        pengunjung = get_object_or_404(Pengunjung, pk=idp)

        nama = request.POST.get("nama")
        email = request.POST.get("email")

        # Cek email unik selain dirinya sendiri
        if Pengunjung.objects.filter(email=email).exclude(pk=idp).exists():
            return JsonResponse({'success': False, 'errors': {'email': ['Email sudah digunakan']}})

        pengunjung.nama = nama
        pengunjung.email = email

        try:
            pengunjung.full_clean()
            pengunjung.save()
            return JsonResponse({'success': True})
        except ValidationError as e:
            return JsonResponse({'success': False, 'errors': e.message_dict})

    return JsonResponse({'success': False})
# =====================================
# Hapus Pengunjung
# =====================================
def hapus_pengunjung(request, id):
    if request.method == "POST":
        pengunjung = get_object_or_404(Pengunjung, pk=id)
        pengunjung.delete()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False, 'message': 'Metode harus POST'})


def hapus_pengunjung(request, id):
    pengunjung = get_object_or_404(Pengunjung, pk=id)
    pengunjung.delete()
    return JsonResponse({'success': True})
