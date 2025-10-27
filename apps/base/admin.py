# regions/admin.py
from django.contrib import admin
from .models import Oblast, Raion, Aiyl, Village

@admin.register(Oblast)
class OblastAdmin(admin.ModelAdmin):
    list_display = ('title',)

@admin.register(Raion)
class RaionAdmin(admin.ModelAdmin):
    list_display = ('text', 'oblast')
    list_filter = ('oblast',)

@admin.register(Aiyl)
class AiylAdmin(admin.ModelAdmin):
    list_display = ('subtext', 'raion')
    list_filter = ('raion',)

@admin.register(Village)
class VillageAdmin(admin.ModelAdmin):
    list_display = ('aiyl_name', 'aiyl')
    list_filter = ('aiyl',)
