from django.core.exceptions import ValidationError
from django.utils import timezone


def validate_future_date(value):
    if value < timezone.localdate():
        raise ValidationError(
            "A data %(value)s já passou.",
            params={"value": value.strftime("%d/%m/%Y")},
        )
