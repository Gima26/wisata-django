from django.shortcuts import render
from django.http import HttpResponse
from .models import Admin, Pengelola , event, FasilitasWisata,Pengunjung, Notifikasi, Galeri
from .decorators import login_required

@login_required
def paneladmin(request):
      return render(request, 'utama.html')

@login_required
def data_admin(request):
    # Ambil semua data admin dari database
    semua_admin = Admin.objects.all().order_by('id')  # bisa diurutkan berdasarkan id

    # Kirim data ke template
    context = {
        'admin_list': semua_admin
    }
    return render(request, 'data_admin.html', context)

@login_required
def data_pengelola(request):
    # Ambil semua data pengelola dari database
    semua_pengelola = Pengelola.objects.all().order_by('id_pengelola')

    # Kirim data ke template
    context = {
        'pengelola_list': semua_pengelola
    }
    return render(request, 'data_pengelola.html', context)

@login_required
def daftar_event(request):
    events = event.objects.all().order_by('id_event')
    return render(request, 'data_event.html', {'daftar_event': events})

@login_required
def daftar_fasilitas(request):
    daftar_fasilitas = FasilitasWisata.objects.all().order_by('id_fasilitas')
    return render(request, 'data_fasilitas.html', {'daftar_fasilitas': daftar_fasilitas})

@login_required
def daftar_pengunjung(request):
    data = {
        'daftar_pengunjung': Pengunjung.objects.all()
    }
    return render(request, 'data_pengunjung.html', data)

@login_required
def daftar_notifikasi(request):
    notifikasi_list = Notifikasi.objects.select_related('id_pengunjung').all()
    pengunjung_list = Pengunjung.objects.all()
    return render(request, 'data_notifikasi.html', {
        'daftar_notifikasi': notifikasi_list,
        'pengunjung_list': pengunjung_list
    })

@login_required
def daftar_galeri(request):
    galeri_list = Galeri.objects.all().order_by('id_galeri')
    return render(request, 'data_galeri.html', {'galeri_list': galeri_list})