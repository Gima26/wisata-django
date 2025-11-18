from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from authlogin import views as authlogin_views
from . import (
    views,
    adminviews,
    pengelolaviews,
    eventviews,
    fasilitasviews,
    pengunjungviews,
    notifikasiviews,
    galeriviews
)

urlpatterns = [
    # Panel Admin
    path('', views.paneladmin, name='paneladmin'),

    # Admin
    path('data_admin/', views.data_admin, name='data_admin'),
    path('simpanadmin/', adminviews.simpanadmin, name='simpanadmin'),
    path('edit-admin/', adminviews.edit_admin, name='edit_admin'),
    path('hapus-admin/<int:id>/', adminviews.hapus_admin, name='hapus_admin'),

    # Pengelola
    path('data_pengelola/', views.data_pengelola, name='data_pengelola'),
    path('simpan-pengelola/', pengelolaviews.simpan_pengelola, name='simpan_pengelola'),
    path('edit-pengelola/', pengelolaviews.edit_pengelola, name='edit_pengelola'),
    path('hapus-pengelola/<int:id>/', pengelolaviews.hapus_pengelola, name='hapus_pengelola'),

    # Event
    path('daftar_event/', views.daftar_event, name='daftar_event_admin'),
    path('simpan_event/', eventviews.simpan_event, name='simpan_event'),
    path('edit/', eventviews.edit_event, name='edit_event'),
    path('event/hapus/<int:id>/', eventviews.hapus_event, name='hapus_event'),

    # Fasilitas
    path('daftar_fasilitas/', views.daftar_fasilitas, name='daftar_fasilitas_admin'),
    path('fasilitas/simpan/', fasilitasviews.simpan_fasilitas, name='simpan_fasilitas'),
    path('fasilitas/edit/', fasilitasviews.edit_fasilitas, name='edit_fasilitas'),
    path('fasilitas/hapus/<int:id>/', fasilitasviews.hapus_fasilitas, name='hapus_fasilitas'),

    # Pengunjung
    path('daftar_pengunjung/', views.daftar_pengunjung, name='daftar_pengunjung_admin'),
    path('pengunjung/simpan/', pengunjungviews.simpan_pengunjung, name='simpan_pengunjung'),
    path('pengunjung/edit/', pengunjungviews.edit_pengunjung, name='edit_pengunjung'),
    path('pengunjung/hapus/<int:id>/', pengunjungviews.hapus_pengunjung, name='hapus_pengunjung'),

    # Notifikasi
    path('daftar_notifikasi/', views.daftar_notifikasi, name='daftar_notifikasi_admin'),
    path('notifikasi/simpan/', notifikasiviews.simpan_notifikasi, name='simpan_notifikasi'),
    path('notifikasi/edit/', notifikasiviews.edit_notifikasi, name='edit_notifikasi'),
    path('notifikasi/hapus/<int:id_notifikasi>/', notifikasiviews.hapus_notifikasi, name='hapus_notifikasi'),

    # Galeri
    path('daftar_galeri/', views.daftar_galeri, name='daftar_galeri_admin'),
    path('galeri/simpan/', galeriviews.simpan_galeri, name='simpan_galeri'),
    path('galeri/edit/', galeriviews.edit_galeri, name='edit_galeri'),
    path('galeri/hapus/<int:id_galeri>/', galeriviews.hapus_galeri, name='hapus_galeri'),
    path('logout/', authlogin_views.logout_view, name='logout'),
]

# Tambahkan ini supaya file media bisa diakses saat DEBUG=True
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
