from django.shortcuts import render, redirect

def beranda(request):
    return render(request, 'login.html')

def logout_view(request):
    request.session.flush()  # hapus semua session
    return redirect('/login/')