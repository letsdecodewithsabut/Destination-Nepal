from django.db import models


class Destination(models.Model):
    # Model for storing destination information
    name = models.CharField(max_length=100)  # Name of the destination
    location = models.CharField(max_length=100)  # Location of the destination
    description = models.TextField()  # Detailed description
    best_season = models.CharField(max_length=50)  # Best season to visit
    image = models.ImageField(upload_to='destinations/')  # Image upload field

    def __str__(self):
        return self.name


class TrekRoute(models.Model):
    # Model for storing trek route information related to a destination
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE)  # Link to Destination
    distance = models.CharField(max_length=50)  # Distance of the trek
    duration = models.CharField(max_length=50)  # Duration of the trek
    difficulty = models.CharField(max_length=50)  # Difficulty level
    route_description = models.TextField()  # Description of the route

    def __str__(self):
        return f"{self.destination.name} - {self.distance}"