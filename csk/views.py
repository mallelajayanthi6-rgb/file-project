from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def captain(request):
    return HttpResponse('ms dhoni')

def vicecaptain(request):
    return HttpResponse('jayanthi')
