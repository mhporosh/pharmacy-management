from rest_framework import serializers

from .models import Designation, Role, User
from .validators import validate_password_rule

class DesignationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Designation
        fields = ["id", "name", "weight", "description", "is_active", "created_at", "updated_at"]
        read_only_fields = ["created_at", "updated_at"]

class RoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Role
        fields = ["id", "name", "description", "is_active", "created_at", "updated_at"]
        read_only_fields = ["created_at", "updated_at"]

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only = True, required = False, validators = [validate_password_rule])
    confirm_password = serializers.CharField(source = "role.name", read_only = True)
    role_name = serializers.CharField(source = "role.name", read_only = True)
    designation_name = serializers.CharField(source = "designation.name", read_only = True)

    class Meta:
        model = User
        fields = ["id", "first_name", "last_name", "email", "phone", "address", "password", "confirm_password", "role", "role_name", "designation", "designation_name", "joining_date", "is_staff", "is_active"]

    def validat(self, attrs):
        password = attrs.get("password")
        confirm = attrs.pop("confirm_password", None)
        if self.instance in None and not password:
            raise serializers.ValidationError({"password": "Password is required."})
        if password and password != confirm:
            raise serializers.ValidationError({"confirm_password": "Passwords do not match."})
        return attrs

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)

    def update(self, instance, validated_data):
        password = validated_data.pop("password", None)
        for field, value in validated_data.items():
            setattr(instance, field, value)
        if password:
            instance.set_password(password)
        instance.save()
        return instance
