from django.shortcuts import get_object_or_404
from django.http import JsonResponse
from panneladmin.models import Galeri
from .forms import GaleriForm

def simpan_galeri(request):
    if request.method == 'POST':
        form = GaleriForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return JsonResponse({'success': True})
    return JsonResponse({'success': False})

def edit_galeri(request):
    if request.method == 'POST':
        id_galeri = request.POST.get('id_galeri')
        galeri = get_object_or_404(Galeri, id_galeri=id_galeri)
        form = GaleriForm(request.POST, request.FILES, instance=galeri)
        if form.is_valid():
            form.save()
            return JsonResponse({'success': True})
    return JsonResponse({'success': False})

def hapus_galeri(request, id_galeri):
    galeri = get_object_or_404(Galeri, id_galeri=id_galeri)
    galeri.delete()
    return JsonResponse({'success': True})
