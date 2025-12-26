from django.contrib import admin
from .models import ExchangeRate

class ExchangeRateAdmin(admin.ModelAdmin):
    list_display = ('date', 'currency', 'rate', 'source')
    list_filter = ('currency', 'date')
    search_fields = ('currency',)

admin.site.register(ExchangeRate, ExchangeRateAdmin)