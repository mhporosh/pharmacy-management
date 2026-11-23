from django.contrib import admin
from .models import Designation, Role, User

# Register your models here.
admin.site.register(Designation)
admin.site.register(Role)
admin.site.register(User)