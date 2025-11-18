from django import forms
from panneladmin.models import Galeri

class GaleriForm(forms.ModelForm):
    class Meta:
        model = Galeri
        fields = ['judul', 'keterangan', 'gambar']
