class SoftDeleteMixin:
    def perform_destroy(self, instance):
        instance.is_active = False
        instance.save()