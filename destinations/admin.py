from django.contrib import admin
from .models import Destination, DestinationImage


@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ("name","category", "region")
    list_filter = ("category", "region")
    search_fields = ("name", "region")
    prepopulated_fields = {"slug": ("name",)}

@admin.register(DestinationImage)
class DestinationImageAdmin(admin.ModelAdmin):
    list_display = ("destination", "caption")
    list_filter = ("destination",)
    search_fields = ("destination__name", "caption")


