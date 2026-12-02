from rest_framework import viewsets
from pharmacy.mixins import SoftDeleteMixin
from .models import Designation, Role, User
from .serializers import DesignationSerializer, RoleSerializer, UserSerializer

class DesignationViewSet(SoftDeleteMixin, viewsets.ModelViewSet):
    queryset = Designation.objects.all().order_by("weight")
    serializer_class = DesignationSerializer

class RoleViewSet(SoftDeleteMixin, viewsets.ModelViewSet):
    queryset = Role.objects.all().order_by("id")
    serializer_class = RoleSerializer

class UserViewSet(SoftDeleteMixin, viewsets.ModelViewSet):
    queryset = User.objects.select_related("role", "designation").order_by("id")
    serializer_class = UserSerializer

class StaffViewSet(UserViewSet):
    queryset = (User.objects.select_related("role", "designation").filter(is_staff = True).order_by("id"))

    def perform_create(self, serializer):
        serializer.save(is_staff = True)