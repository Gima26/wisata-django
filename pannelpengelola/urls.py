from django.conf import settings
from django.conf.urls.static import static
from django.urls import path

from . import (
    views,
    eventviews,
    fasilitasviews,
    pengunjungviews,
    notifikasiviews,
    galeriviews
)

urlpatterns = [
    # Panel Admin
    path('', views.panelpengelola, name='panelpengelola'),
    # Event
    path('daftar_event/', views.daftar_event, name='daftar_event'),
    path('simpan_event/', eventviews.simpan_event, name='simpan_event'),
    path('edit/', eventviews.edit_event, name='edit_event'),
    path('event/hapus/<int:id>/', eventviews.hapus_event, name='hapus_event'),

    # Fasilitas
    path('daftar_fasilitas/', views.daftar_fasilitas, name='daftar_fasilitas'),
    path('fasilitas/simpan/', fasilitasviews.simpan_fasilitas, name='simpan_fasilitas'),
    path('fasilitas/edit/', fasilitasviews.edit_fasilitas, name='edit_fasilitas'),
    path('fasilitas/hapus/<int:id>/', fasilitasviews.hapus_fasilitas, name='hapus_fasilitas'),

    # Pengunjung
    path('daftar_pengunjung/', views.daftar_pengunjung, name='daftar_pengunjung'),
    path('pengunjung/simpan/', pengunjungviews.simpan_pengunjung, name='simpan_pengunjung'),
    path('pengunjung/edit/', pengunjungviews.edit_pengunjung, name='edit_pengunjung'),
    path('pengunjung/hapus/<int:id>/', pengunjungviews.hapus_pengunjung, name='hapus_pengunjung'),

    # Notifikasi
    path('daftar_notifikasi/', views.daftar_notifikasi, name='daftar_notifikasi'),
    path('notifikasi/simpan/', notifikasiviews.simpan_notifikasi, name='simpan_notifikasi'),
    path('notifikasi/edit/', notifikasiviews.edit_notifikasi, name='edit_notifikasi'),
    path('notifikasi/hapus/<int:id_notifikasi>/', notifikasiviews.hapus_notifikasi, name='hapus_notifikasi'),

    # Galeri
    path('daftar_galeri/', views.daftar_galeri, name='daftar_galeri'),
    path('galeri/simpan/', galeriviews.simpan_galeri, name='simpan_galeri'),
    path('galeri/edit/', galeriviews.edit_galeri, name='edit_galeri'),
    path('galeri/hapus/<int:id_galeri>/', galeriviews.hapus_galeri, name='hapus_galeri'),
]

# Tambahkan ini supaya file media bisa diakses saat DEBUG=True
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
