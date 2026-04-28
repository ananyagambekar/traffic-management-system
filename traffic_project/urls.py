"""
URL configuration for traffic_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from traffic_app import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # Home
    path('', views.index, name='home'),

    # Detail Page
    path('intersection/<int:id>/', views.detail, name='detail'),

    # Signal Control
    path('change/<int:id>/<str:state>/', views.change_signal, name='change_signal'),

    # Emergency
    path('emergency/<int:id>/', views.trigger_emergency, name='emergency'),
    path('clear_emergency/<int:id>/', views.clear_emergency, name='clear_emergency'),

    # Vehicles
    path('add_vehicle/<int:id>/', views.add_vehicle, name='add_vehicle'),
    path('clear_vehicles/<int:id>/', views.clear_vehicles, name='clear_vehicles'),
]