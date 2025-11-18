from django import forms
from .models import Galeri

class GaleriForm(forms.ModelForm):
    class Meta:
        model = Galeri
        fields = ['judul', 'keterangan', 'gambar']
