from django.contrib import admin
from django.db.models import Sum
from decimal import Decimal
from .models import Customer

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('name', 'start_date', 'sponsor_amount_usd', 'get_sponsor_amount_afn', 
                   'get_commission_usd', 'get_commission_afn', 'usd_to_afn_rate')
    
    list_filter = ('start_date',)
    search_fields = ('name',)
    
    fields = ('name', 'start_date', 'sponsor_amount_usd', 'usd_to_afn_rate')
    
    def get_sponsor_amount_afn(self, obj):
        try:
            return f"{obj.sponsor_amount_afn:,.2f} AFN"
        except:
            return "0.00 AFN"
    get_sponsor_amount_afn.short_description = "مبلغ به افغانی"
    
    def get_commission_usd(self, obj):
        try:
            return f"{obj.commission_usd:,.2f} USD"
        except:
            return "0.00 USD"
    get_commission_usd.short_description = "کمیسیون (USD)"
    
    def get_commission_afn(self, obj):
        try:
            return f"{obj.commission_afn:,.2f} AFN"
        except:
            return "0.00 AFN"
    get_commission_afn.short_description = "کمیسیون (AFN)"
    
    # جلوگیری از نمایش propertyها در فرم اضافه کردن
    def get_readonly_fields(self, request, obj=None):
        if obj:  # در حالت ویرایش
            return ()
        return ()  # در حالت ایجاد، فقط فیلدهای اصلی نمایش داده بشن

admin.site.site_header = "سیستم مدیریت پروموت"
admin.site.site_title = "پنل مدیریت"
admin.site.index_title = "داشبورد مدیریت"