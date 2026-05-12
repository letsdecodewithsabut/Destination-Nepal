from django.shortcuts import render, get_object_or_404
from .models import Destination


def index(request):
    # View for homepage: list all destinations
    destinations = Destination.objects.all()
    return render(request, 'index.html', {'destinations': destinations})


def detail(request, id):
    # View for destination detail page: show destination and its trek routes
    destination = get_object_or_404(Destination, id=id)
    trek_routes = destination.trekroute_set.all()
    return render(request, 'detail.html', {'destination': destination, 'trek_routes': trek_routes})