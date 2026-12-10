from django.contrib import admin

from .forms import EventModelForm
from .models import Event


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    form = EventModelForm
