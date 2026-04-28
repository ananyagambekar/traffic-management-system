from django.contrib import admin

# Register your models here.

from .models import Intersection, Approach, Vehicle

class ApproachInline(admin.TabularInline):
    model = Approach
    extra = 1

class IntersectionAdmin(admin.ModelAdmin):
    inlines = [ApproachInline]

admin.site.register(Intersection, IntersectionAdmin)
admin.site.register(Vehicle)