from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return HttpResponse("Home sahifa")

def search(request):
    info = request.GET.get('q')

    if not info:
        return HttpResponse("Nimani qidirmoqchi edingiz")

    return HttpResponse(f"{info} qidirilmoqda ...")
