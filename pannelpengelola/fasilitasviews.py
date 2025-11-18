from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from panneladmin.models import FasilitasWisata

# Simpan fasilitas baru
def simpan_fasilitas(request):
    if request.method == "POST":
        nama = request.POST.get('nama')
        keterangan = request.POST.get('keterangan', '')
        if not nama:
            return JsonResponse({'success': False, 'errors': {'nama': ['Nama wajib diisi']}})
        f = FasilitasWisata.objects.create(nama=nama, keterangan=keterangan)
        return JsonResponse({'success': True})
    return JsonResponse({'success': False, 'errors': {'method': ['Metode harus POST']}})

# Edit fasilitas
def edit_fasilitas(request):
    if request.method == "POST":
        id = request.POST.get('id')
        nama = request.POST.get('nama')
        keterangan = request.POST.get('keterangan', '')
        if not id or not nama:
            return JsonResponse({'success': False, 'errors': {'nama': ['Data tidak lengkap']}})
        f = get_object_or_404(FasilitasWisata, pk=id)
        f.nama = nama
        f.keterangan = keterangan
        f.save()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False, 'errors': {'method': ['Metode harus POST']}})

# Hapus fasilitas
def hapus_fasilitas(request, id):
    if request.method == "POST":
        f = get_object_or_404(FasilitasWisata, pk=id)
        f.delete()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False, 'errors': {'method': ['Metode harus POST']}})
