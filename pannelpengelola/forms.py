from django import forms
from panneladmin.models import event
from django import forms
from panneladmin.models import Galeri, Admin, Pengelola, event, FasilitasWisata, Pengunjung, Notifikasi

class GaleriForm(forms.ModelForm):
    class Meta:
        model = Galeri
        fields = ['judul', 'keterangan', 'gambar']

class EventForm(forms.ModelForm):
    class Meta:
        model = event
        fields = ['judul', 'event', 'tanggal']
