from django.db import models

class ExchangeRate(models.Model):
    date = models.DateField()
    currency = models.CharField(max_length=3)  # USD, EUR, CNY
    rate = models.FloatField()
    source = models.CharField(max_length=100, default="BCM")
    
    class Meta:
        unique_together = ['date', 'currency']
        ordering = ['-date']
    
    def __str__(self):
        return f"{self.date} - {self.currency}: {self.rate}"