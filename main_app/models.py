from django.db import models
from django.utils import timezone
from decimal import Decimal

class Customer(models.Model):
    name = models.CharField(max_length=200, verbose_name="نام مشتری")
    start_date = models.DateField(default=timezone.now, verbose_name="تاریخ شروع اسپانسر")
    sponsor_amount_usd = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="مبلغ اسپانسر (دلار)", default=0)
    usd_to_afn_rate = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="نرخ دلار به افغانی", default=70.50)
    
    class Meta:
        verbose_name = "مشتری"
        verbose_name_plural = "مشتریان"
        ordering = ['-start_date']
    
    @property
    def sponsor_amount_afn(self):
        """محاسبه خودکار مبلغ به افغانی"""
        if self.sponsor_amount_usd is None or self.usd_to_afn_rate is None:
            return Decimal('0')
        return self.sponsor_amount_usd * self.usd_to_afn_rate
    
    @property
    def commission_usd(self):
        """محاسبه خودکار کمیسیون به دلار"""
        if self.sponsor_amount_usd is None:
            return Decimal('0')
        
        if self.sponsor_amount_usd < 1:
            return Decimal('0')
        elif 1 <= self.sponsor_amount_usd <= 5:
            return Decimal('1')
        else:
            return self.sponsor_amount_usd * Decimal('0.20')
    
    @property
    def commission_afn(self):
        """محاسبه خودکار کمیسیون به افغانی"""
        if self.commission_usd is None or self.usd_to_afn_rate is None:
            return Decimal('0')
        return self.commission_usd * self.usd_to_afn_rate
    
    def __str__(self):
        return f"{self.name}"