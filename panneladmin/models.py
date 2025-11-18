import os
from django.db import models
from django.conf import settings


class Admin(models.Model):
    nama = models.CharField(max_length=100)
    email = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=255)

    class Meta:
        db_table = 'tb_admin'   # gunakan tabel admin di MySQL

    def __str__(self):
        return self.nama

class Pengelola(models.Model):
    id_pengelola = models.AutoField(primary_key=True)
    nama = models.CharField(max_length=100)
    email = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=255)

    class StatusChoices(models.TextChoices):
        AKTIF = 'aktif', 'Aktif'
        NONAKTIF = 'blokir', 'Diblokir'

    status = models.CharField(
        max_length=20,
        choices=StatusChoices.choices,
        default=StatusChoices.AKTIF
    )

    class Meta:
        db_table = 'tb_pengelola'

    def __str__(self):
        return self.nama

class event(models.Model):
    id_event = models.AutoField(primary_key=True)
    judul = models.CharField(max_length=100)
    event = models.CharField(max_length=10000)
    tanggal = models.DateField()            # otomatis format YYYY-MM-DD


    class Meta:
        db_table = 'tb_event'   # gunakan tabel admin di MySQL

    def __str__(self):
        return self.nama

class FasilitasWisata(models.Model):
    id_fasilitas = models.AutoField(primary_key=True)
    nama = models.CharField(max_length=100)
    keterangan = models.TextField(null=True, blank=True)  # Kolom baru

    class Meta:
        db_table = 'tb_fasilitas_wisata'

    def __str__(self):
        return self.nama
class Pengunjung(models.Model):
    id_pengunjung = models.AutoField(primary_key=True)
    nama = models.CharField(max_length=100)
    email = models.CharField(max_length=100)

    class Meta:
        db_table = 'tb_pengunjung'

    def __str__(self):
        return self.nama
class Notifikasi(models.Model):
    id_notifikasi = models.AutoField(primary_key=True)
    judul = models.CharField(max_length=100)
    keterangan = models.TextField(null=True, blank=True)
    tanggal = models.DateField(null=True, blank=True)

    id_pengunjung = models.ForeignKey(
        'Pengunjung',              # relasi ke tabel pengunjung
        on_delete=models.SET_NULL, # jika pengunjung dihapus → set NULL
        null=True,
        blank=True,
        db_column='id_pengunjung'
    )

    class Meta:
        db_table = 'tb_notifikasi'

    def __str__(self):
        return self.judul
def upload_to_galeri(instance, filename):
    # Tentukan folder upload
    upload_dir = os.path.join(settings.MEDIA_ROOT, 'galeri')
    # Buat folder jika belum ada
    if not os.path.exists(upload_dir):
        os.makedirs(upload_dir)
    # Return path relatif untuk ImageField
    return f'galeri/{filename}'

class Galeri(models.Model):
    id_galeri = models.AutoField(primary_key=True)
    judul = models.CharField(max_length=100)
    keterangan = models.TextField(null=True, blank=True)
    gambar = models.ImageField(upload_to=upload_to_galeri, null=True, blank=True)

    class Meta:
        db_table = 'tb_galeri'

    def __str__(self):
        return self.judul
class Pesan(models.Model):
    id_pesan = models.AutoField(primary_key=True)
    id_pengunjung = models.ForeignKey(
        'Pengunjung',  # nama model tujuan
        on_delete=models.CASCADE,  # jika pengunjung dihapus, pesannya ikut terhapus
        related_name='pesan'
    )
    keterangan = models.TextField(null=True, blank=True)
    tanggal = models.DateTimeField(auto_now_add=True)  # otomatis diisi saat create

    class Meta:
        db_table = 'tb_pesan'
        verbose_name = 'Pesan'
        verbose_name_plural = 'Pesan'

    def __str__(self):
        return f"{self.id_pengunjung.nama} - {self.keterangan[:30]}..."




