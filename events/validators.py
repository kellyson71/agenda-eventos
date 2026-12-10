from django.core.exceptions import ValidationError
from django.utils import timezone


def validate_future_date(value):
    if value < timezone.localdate():
        raise ValidationError(
            "A data %(value)s já passou.",
            params={"value": value.strftime("%d/%m/%Y")},
        )


def validate_file_size(file):
    if file.size > 2 * 1024 * 1024:
        raise ValidationError("Banner maior que 2 MB.")
