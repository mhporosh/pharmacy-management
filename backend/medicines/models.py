from django.db import models
from accounts.models import BaseModel

# Create your models here.
class Medicine(BaseModel):
    name = models.CharField(max_length=150, db_index=True)

    generic_name = models.CharField(max_length=255, blank=True, db_index=True)

    strength = models.CharField(max_length=100, blank=True, null=True, help_text="e.g., 500mg")

    dosage_form = models.CharField(max_length=100, blank=True, null=True)

    manufacturer = models.CharField(max_length=255, blank=True, null=True)

    unit_size = models.CharField(max_length=100, blank=True, null=True, help_text="e.g., 100's pack, 60ml bottle")

    price = models.DecimalField(max_digits=10, decimal_places=2)

    unit_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    stock = models.PositiveIntegerField(default=0)

    expiry_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.name} - ({self.strength})"