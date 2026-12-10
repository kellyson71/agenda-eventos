from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse, reverse_lazy
from django.utils import timezone
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import EventModelForm
from .mixins import AuthorRequiredMixin, TicketFormSetMixin
from .models import Event


class EventListView(ListView):
    template_name = "events/index.html"
    context_object_name = "events"

    def get_queryset(self):
        return Event.objects.filter(date__gte=timezone.localdate()).order_by("date")


class EventDetailView(DetailView):
    model = Event


class EventCreateView(LoginRequiredMixin, TicketFormSetMixin, CreateView):
    model = Event
    form_class = EventModelForm

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse("events:detail", kwargs={"pk": self.object.pk})


class EventUpdateView(AuthorRequiredMixin, TicketFormSetMixin, UpdateView):
    model = Event
    form_class = EventModelForm
    success_url = reverse_lazy("events:index")


class EventDeleteView(AuthorRequiredMixin, DeleteView):
    model = Event
    success_url = reverse_lazy("events:index")
