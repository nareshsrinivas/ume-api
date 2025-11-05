from django.db import models
from django.utils.translation import gettext_lazy as _
from django.core.validators import RegexValidator

class SampleModel(models.Model):
    username = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    mobile_number = models.CharField(
        _("mobile number"),
        max_length=10,
        unique=True,
        validators=[
            RegexValidator(r'^\d{10}$', message="Enter a valid 10-digit mobile number.")
        ]
    )

    def __str__(self):
        return self.username
