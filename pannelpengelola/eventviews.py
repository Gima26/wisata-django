from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from panneladmin.models import event
from panneladmin.forms import EventForm

@csrf_exempt
def simpan_event(request):
    if request.method == 'POST':
        form = EventForm(request.POST)
        if form.is_valid():
            e = form.save()
            return JsonResponse({'success': True, 'event': {'id': e.id_event}})
        else:
            return JsonResponse({'success': False, 'errors': form.errors})
    return JsonResponse({'success': False, 'errors': 'Invalid request'})

@csrf_exempt
def edit_event(request):
    if request.method == 'POST':
        id = request.POST.get('id')
        e = get_object_or_404(event, id_event=id)
        form = EventForm(request.POST, instance=e)
        if form.is_valid():
            form.save()
            return JsonResponse({'success': True, 'event': {'id': e.id_event}})
        else:
            return JsonResponse({'success': False, 'errors': form.errors})
    return JsonResponse({'success': False, 'errors': 'Invalid request'})

@csrf_exempt
def hapus_event(request, id):
    if request.method == 'POST':
        e = get_object_or_404(event, id_event=id)
        e.delete()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False, 'errors': 'Invalid request'})
