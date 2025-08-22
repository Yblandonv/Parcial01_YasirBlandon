from django.db.models import Count, Avg, Q
from django.shortcuts import render, redirect
from .forms import FlightForm
from .models import Flight


def home(request):
    return render(request, 'flights/home.html')


def flight_create(request):
    if request.method == 'POST':
        form = FlightForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('flight_list')  # después de guardar, vamos a la lista
    else:
        form = FlightForm()
    return render(request, 'flights/flight_form.html', {'form': form})


def flight_list(request):
    flights = Flight.objects.order_by('price')
    return render(request, 'flights/flight_list.html', {'flights': flights})


def flight_stats(request):
    stats = Flight.objects.aggregate(
        nacionales=Count('id', filter=Q(type='Nacional')),
        internacionales=Count('id', filter=Q(type='Internacional')),
        promedio_nacional=Avg('price', filter=Q(type='Nacional')),
    )
    return render(request, 'flights/flight_stats.html', {'stats': stats})

