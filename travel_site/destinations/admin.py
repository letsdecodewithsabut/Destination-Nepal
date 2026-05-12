from django.contrib import admin
from .models import Destination, TrekRoute

# Register models in admin panel for easy management
admin.site.register(Destination)
admin.site.register(TrekRoute)