from django.db import models
from accounts.models import BaseModel

# Create your models here.
class Medicine(BaseModel):
    name = models.CharField(max_length=150, db_index=True)
    generic_name = models.CharField(max_length=150, blank=True, db_index=True)
    unit_size = models.IntegerField(help_text="e.g., 500 for 500mg", null=True, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    expiry_date = models.DateField()
    stock = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} ({self.unit_size}mg)"