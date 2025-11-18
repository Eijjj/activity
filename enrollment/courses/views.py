from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def courses(request):
    return HttpResponse('COURSES')

def greet(request):
    return HttpResponse('COURSES!')

def bsit_course(request):
    return HttpResponse('BSIT COURSE')

def bspa_course(request):
    return HttpResponse('BSPA COURSE')

def bsa_course(request):
    return HttpResponse('BSA COURSE')

