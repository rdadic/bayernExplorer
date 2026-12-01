from django.shortcuts import render, get_object_or_404
from .models import Destination
from django.db.models import Q

def destination_list(request):

    query = request.GET.get("query","")
    region = request.GET.get("region","")
    category = request.GET.get("category","")

    destinations = Destination.objects.all()

    if query:
        destinations = destinations.filter(
            Q(name__icontains = query) |
            Q(region__icontains = query) |
            Q(description__icontains = query)
        )

    if region:
        destinations = destinations.filter(region = region)

    if category:
        destinations = destinations.filter(category = category)

    context = {
        "destinations": destinations,
        "query": query,
        "selected_region": region,
        "selected_category": category,
    }

    return render(
        request,
        "destinations/destination_list.html", 
        context
    )


def destination_detail(request, slug):

    destination = get_object_or_404(
        Destination, 
        slug=slug
    )

    context = {
        "destination": destination
    }

    return render(
        request,
        "destinations/destination_detail.html", 
        context

    )

def destination_map(request):

    destinations = Destination.objects.exclude(latitude__isnull = True).exclude(longitude__isnull=True)

    return render(
        request,
        "destinations/destination_map.html",
        {"destinations": destinations}
    )
