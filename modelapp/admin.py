from django.contrib import admin
from .models import SampleModel

@admin.register(SampleModel)
class SampleModelAdmin(admin.ModelAdmin):
    list_display = ('id', 'username', 'email', 'mobile_number')
    search_fields = ('username', 'email', 'mobile_number')
