from django.urls import path
from . import views,loginviews

urlpatterns = [
    path('', views.beranda, name='beranda'),
    path('login/', loginviews.login_view, name='login'),
   
]
