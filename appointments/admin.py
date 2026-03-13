from django.contrib import admin
from .models import Availability, Booking
from .models import UserProfile

admin.site.register(Availability)
admin.site.register(Booking)
admin.site.register(UserProfile)