from django.contrib import admin

# Register your models here.

from .models import Provinsi, Kabkota, District

@admin.register(Provinsi)
class ProvinsiAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'alt_name', 'latitude', 'longitude')
    search_fields= ('id', 'name', 'alt_name')
    ordering = ('id',)

@admin.register(Kabkota)
class KabkotaAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'province')
    search_fields = ('id', 'name', 'alt_name')
    list_filter = ('province',)
    ordering = ('id',)

@admin.register(District)
class DistrictAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'regency')
    search_fields = ('id', 'name', 'alt_name')
    list_filter = ('regency__province', 'regency')
    ordering = ('id',)
