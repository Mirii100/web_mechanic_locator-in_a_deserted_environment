from django.contrib import admin

# Register your models here.
# mechanics/admin.py
from django.contrib import admin
from .models import Mechanic

admin.site.register(Mechanic)
