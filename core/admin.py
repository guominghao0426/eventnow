from django.contrib import admin

# Register your models here.
from .models import Event, Session, Registration

admin.site.register(Event)
admin.site.register(Session)
admin.site.register(Registration)
