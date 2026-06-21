from django.urls import path
from . import views

urlpatterns = [
    path('', views.receptionist, name='receptionist'),
    path('call-next/', views.call_next, name='call_next'),
    path('waiting-room/', views.waiting_room, name='waiting_room'),
    path('doctor/', views.doctor_dashboard, name='doctor_dashboard'),
    path('track/', views.token_lookup, name='token_lookup'),
]