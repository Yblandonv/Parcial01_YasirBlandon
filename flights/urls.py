from django.urls import path
from . import views


urlpatterns = [
path('', views.home, name='home'),
path('registrar/', views.flight_create, name='flight_create'),
path('listar/', views.flight_list, name='flight_list'),
path('estadisticas/', views.flight_stats, name='flight_stats'),
]