from django.urls import path
from . import views

urlpatterns = [
    path('courses/', views.courses, name='COURSES'),
    path('greet/', views.greet, name='GREEETS'),
    path('courses1/', views.bsit_course, name='BSIT COURSE'),
    path('courses2/', views.bspa_course, name='BSPA COURSE'),
    path('courses3/', views.bsa_course, name='BSA COURSE'),

]