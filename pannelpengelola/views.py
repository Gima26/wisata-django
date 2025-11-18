from django.shortcuts import render
from django.http import HttpResponse
from panneladmin.models import Pengelola, event, FasilitasWisata, Pengunjung, Notifikasi, Galeri
from panneladmin.decorators import login_required

@login_required
def panelpengelola(request):
    return render(request, 'utama1.html')

@login_required
def daftar_event(request):
    events = event.objects.all().order_by('id_event')
    return render(request, 'data_event1.html', {'daftar_event': events})

@login_required
def daftar_fasilitas(request):
    daftar_fasilitas = FasilitasWisata.objects.all().order_by('id_fasilitas')
    return render(request, 'data_fasilitas1.html', {'daftar_fasilitas': daftar_fasilitas})

@login_required
def daftar_pengunjung(request):
    data = {
        'daftar_pengunjung': Pengunjung.objects.all()
    }
    return render(request, 'data_pengunjung1.html', data)

@login_required
def daftar_notifikasi(request):
    notifikasi_list = Notifikasi.objects.select_related('id_pengunjung').all()
    pengunjung_list = Pengunjung.objects.all()
    return render(request, 'data_notifikasi1.html', {
        'daftar_notifikasi': notifikasi_list,
        'pengunjung_list': pengunjung_list
    })

@login_required
def daftar_galeri(request):
    galeri_list = Galeri.objects.all().order_by('id_galeri')
    return render(request, 'data_galeri1.html', {'galeri_list': galeri_list})
