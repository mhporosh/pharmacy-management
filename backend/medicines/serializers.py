from rest_framework import serializers
from .models import Medicine

class MedicineSerializer(serializers.ModelSerializer):
    class Meta:
        model = Medicine
        fields = ["id", "name", "generic_name", "strength", "dosage_form", "manufacturer", "unit_size", "price", "unit_price", "stock", "expiry_date", "is_active", "created_at", "updated_at"]
        read_only_fields = ["created_at", "updated_at"]
        extra_kwargs = {
            "price": {"min_value": 0},
            "unit_price": {"min_value": 0},
        }