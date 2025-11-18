from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.core.exceptions import ValidationError
from panneladmin.models import Notifikasi, Pengunjung
from django.views.decorators.csrf import csrf_exempt

def simpan_notifikasi(request):
    if request.method == "POST":
        judul = request.POST.get("judul")
        keterangan = request.POST.get("keterangan")
        tanggal = request.POST.get("tanggal")
        id_pengunjung = request.POST.get("id_pengunjung")

        pengunjung = Pengunjung.objects.filter(pk=id_pengunjung).first() if id_pengunjung else None

        try:
            n = Notifikasi(
                judul=judul,
                keterangan=keterangan,
                tanggal=tanggal if tanggal else None,
                id_pengunjung=pengunjung
            )
            n.full_clean()
            n.save()
            return JsonResponse({'success': True})
        except ValidationError as e:
            return JsonResponse({'success': False, 'errors': e.message_dict})
    return JsonResponse({'success': False})

def edit_notifikasi(request):
    if request.method == "POST":
        idn = request.POST.get("id_notifikasi")
        n = get_object_or_404(Notifikasi, pk=idn)

        n.judul = request.POST.get("judul")
        n.keterangan = request.POST.get("keterangan")
        n.tanggal = request.POST.get("tanggal")
        id_pengunjung = request.POST.get("id_pengunjung")
        n.id_pengunjung = Pengunjung.objects.filter(pk=id_pengunjung).first() if id_pengunjung else None

        try:
            n.full_clean()
            n.save()
            return JsonResponse({'success': True})
        except ValidationError as e:
            return JsonResponse({'success': False, 'errors': e.message_dict})
    return JsonResponse({'success': False})

def hapus_notifikasi(request, id_notifikasi):
    n = get_object_or_404(Notifikasi, pk=id_notifikasi)
    n.delete()
    return JsonResponse({'success': True})
