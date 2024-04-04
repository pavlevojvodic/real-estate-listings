from django.contrib import admin
from .models import PropertyType, Location, Property, Reservation, Newsletter, CustomerMessage, Translation

admin.site.register(PropertyType)
admin.site.register(Location)
admin.site.register(Property)
admin.site.register(Reservation)
admin.site.register(Newsletter)
admin.site.register(CustomerMessage)
admin.site.register(Translation)
