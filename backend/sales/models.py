from django.db import models
from accounts.models import User
from medicines.models import Medicine

# Create your models here.
class Sale(models.Model):
    invoice_no = models.CharField(max_length=30, unique=True)
    cashier = models.ForeignKey(User, on_delete=models.PROTECT, related_name="sales")
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    def __str__(self):
        return f"Invoice: {self.invoice_no}"

class SaleItem(models.Model):
    sale = models.ForeignKey(Sale, on_delete=models.CASCADE, related_name="items")
    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.sale.invoice_no} - {self.quantity} x {self.medicine.name}"