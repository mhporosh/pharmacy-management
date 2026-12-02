from rest_framework import viewsets
from pharmacy.mixins import SoftDeleteMixin
from .models import Medicine
from .serializers import MedicineSerializer

class MedicineViewSet(SoftDeleteMixin, viewsets.ModelViewSet):
    queryset = Medicine.objects.all().order_by("id")
    serializer_class = MedicineSerializer