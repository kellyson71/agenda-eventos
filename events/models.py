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

    class Meta:
        verbose_name = "evento"
        verbose_name_plural = "eventos"

    def __str__(self):
        return self.title
