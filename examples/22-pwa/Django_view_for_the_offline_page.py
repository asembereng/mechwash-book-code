# apps/core/views.py
from django.shortcuts import render

def offline_page(request):
    return render(request, "core/offline.html", status=200)
