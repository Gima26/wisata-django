# forms.py
from django import forms
from panneladmin.models import Pengunjung, Pesan

class PesanForm(forms.Form):
    nama = forms.CharField(max_length=100, label='Nama')
    email = forms.EmailField(label='Email')
    keterangan = forms.CharField(widget=forms.Textarea, label='Pesan')
