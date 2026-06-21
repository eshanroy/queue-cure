from django.contrib import admin
from .models import Patient, ClinicSettings

admin.site.register(Patient)
admin.site.register(ClinicSettings)