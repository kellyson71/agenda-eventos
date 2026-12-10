from django import forms

from .models import Event, Ticket


class EventModelForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ["title", "date", "capacity", "is_online", "link", "banner"]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
        }

    def clean_title(self):
        return self.cleaned_data["title"].strip()

    def clean(self):
        cleaned_data = super().clean()
        if cleaned_data.get("is_online") and not cleaned_data.get("link"):
            self.add_error("link", "Informe o link do evento online.")
        return cleaned_data


TicketFormSet = forms.inlineformset_factory(
    Event,
    Ticket,
    fields=["name", "price"],
    extra=1,
    min_num=1,
    validate_min=True,
    can_delete=True,
)
