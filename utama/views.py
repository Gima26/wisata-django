from django.shortcuts import render, redirect
from .forms import PesanForm
from django.contrib import messages
from panneladmin.models import event, Galeri, FasilitasWisata, Pengunjung, Pesan

def beranda(request):
    testimoni_list = Pesan.objects.select_related('id_pengunjung').order_by('-tanggal')[:10]

    context = {
        'events': event.objects.all().order_by('id_event'),
        'galeri_list': Galeri.objects.all().order_by('id_galeri'),
        'fasilitas_list': FasilitasWisata.objects.all().order_by('id_fasilitas'),
        'testimoni': testimoni_list,
        'form': PesanForm()
    }
    return render(request, 'beranda.html', context)


def kesan_pesan(request):
    if request.method == 'POST':
        form = PesanForm(request.POST)
        if form.is_valid():
            nama = form.cleaned_data['nama']
            email = form.cleaned_data['email']
            keterangan = form.cleaned_data['keterangan']

            # Simpan pengunjung jika email belum ada
            pengunjung, created = Pengunjung.objects.get_or_create(
                email=email,
                defaults={'nama': nama}
            )

            # Simpan pesan
            Pesan.objects.create(
                id_pengunjung=pengunjung,
                keterangan=keterangan
            )

            messages.success(request, 'Terima kasih! Pesan Anda telah tersimpan.')
            return redirect('/')  

    return redirect('/')
