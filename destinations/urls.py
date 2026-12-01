from django.urls import path
from . import views

urlpatterns = [
    path('', views.destination_list, name='destination_list'),
    path("destinations/<slug:slug>/", views.destination_detail, name='destination_detail'),
    path("map/", views.destination_map, name="destination_map")
    
]

