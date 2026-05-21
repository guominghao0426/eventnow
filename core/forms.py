from django import forms
from .models import Event, Session, Registration


class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title', 'description', 'location', 'date']


class SessionForm(forms.ModelForm):
    class Meta:
        model = Session
        fields = ['event', 'title', 'speaker', 'start_time', 'end_time', 'capacity']


class RegistrationForm(forms.ModelForm):
    class Meta:
        model = Registration
        fields = ['user', 'session']