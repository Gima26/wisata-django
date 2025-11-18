from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Django admin default
   #  path('admin/', admin.site.urls),
    path('admin/', include('authlogin.urls')),
    path('login/', include('authlogin.urls')),
    # App utama
    path('', include('utama.urls')),  # ganti 'utama' sesuai nama app utama

    # Panel admin custom
    path('paneladmin/', include('panneladmin.urls')),
    path('panelpengelola/', include('pannelpengelola.urls')),
]

# Serve file media saat DEBUG=True
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
