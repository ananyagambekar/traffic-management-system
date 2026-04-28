from django.shortcuts import render, redirect
from .models import Intersection, Approach, Vehicle


# 🟢 Home Page
def index(request):
    intersections = Intersection.objects.all()
    return render(request, 'index.html', {'intersections': intersections})


# 🟢 Intersection Detail Page
def detail(request, id):
    intersection = Intersection.objects.get(id=id)
    return render(request, 'detail.html', {'intersection': intersection})


# 🔴🟡🟢 Change Signal (State Pattern)
def change_signal(request, id, state):
    approach = Approach.objects.get(id=id)
    approach.current_state = state
    approach.save()
    return redirect(request.META.get('HTTP_REFERER'))


# 🚨 Trigger Emergency (Observer Pattern)
def trigger_emergency(request, id):
    approach = Approach.objects.get(id=id)
    intersection = approach.intersection

    # Selected road becomes GREEN
    approach.current_state = 'GREEN'
    approach.is_emergency_override = True
    approach.save()

    # All others become RED
    others = intersection.approaches.exclude(id=approach.id)
    others.update(current_state='RED', is_emergency_override=False)

    return redirect(request.META.get('HTTP_REFERER'))


# ❌ Clear Emergency
def clear_emergency(request, id):
    approach = Approach.objects.get(id=id)

    approach.is_emergency_override = False
    approach.current_state = 'RED'
    approach.save()

    return redirect(request.META.get('HTTP_REFERER'))


# 🚗 Add Vehicles (Factory Method)
def add_vehicle(request, id):
    if request.method == "POST":
        vehicle_type = request.POST.get("type")
        qty = int(request.POST.get("qty"))

        approach = Approach.objects.get(id=id)

        vehicles = [
            Vehicle(vehicle_type=vehicle_type, current_approach=approach)
            for _ in range(qty)
        ]

        Vehicle.objects.bulk_create(vehicles)

    return redirect(request.META.get('HTTP_REFERER'))


# 🧹 Clear All Vehicles
def clear_vehicles(request, id):
    approach = Approach.objects.get(id=id)
    Vehicle.objects.filter(current_approach=approach).delete()

    return redirect(request.META.get('HTTP_REFERER'))