from django.conf import settings
from django.core.validators import (
    FileExtensionValidator,
    MaxValueValidator,
    MinLengthValidator,
    MinValueValidator,
)
from django.db import models

from .validators import validate_file_size, validate_future_date


class Event(models.Model):
    title = models.CharField("título", max_length=100, validators=[MinLengthValidator(5)])
    date = models.DateField("data", validators=[validate_future_date])
    capacity = models.PositiveIntegerField(
        "capacidade",
        validators=[MinValueValidator(1), MaxValueValidator(500)],
    )
    is_online = models.BooleanField("online", default=False)
    link = models.URLField("link", blank=True)
    banner = models.ImageField(
        "banner",
        upload_to="banners/",
        blank=True,
        validators=[validate_file_size, FileExtensionValidator(["jpg", "jpeg", "png"])],
    )
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        editable=False,
        related_name="events",
        verbose_name="autor",
    )

    class Meta:
        verbose_name = "evento"
        verbose_name_plural = "eventos"

    def __str__(self):
        return self.title


class Ticket(models.Model):
    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name="tickets",
        verbose_name="evento",
    )
    name = models.CharField("nome", max_length=50)
    price = models.DecimalField(
        "preço",
        max_digits=8,
        decimal_places=2,
        validators=[MinValueValidator(0)],
    )

    class Meta:
        verbose_name = "ingresso"
        verbose_name_plural = "ingressos"

    def __str__(self):
        return self.name
