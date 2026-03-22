from django.contrib import admin
from .models import DatasetRepository, ResultRepository,UserRegistration

admin.site.register(DatasetRepository)
admin.site.register(ResultRepository)
admin.site.register(UserRegistration)