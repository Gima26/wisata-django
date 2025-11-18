from django.urls import path
from . import views

urlpatterns = [
    path('', views.beranda, name='beranda'),
    path('beranda', views.beranda, name='beranda'),
    path('admin/', views.beranda, name='beranda'),
    path('kesan_pesan/', views.kesan_pesan, name='kesan_pesan'),
   
]
