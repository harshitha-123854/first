from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def harshi(request):
    return HttpResponse('<h1>this is harshi</h1>')
