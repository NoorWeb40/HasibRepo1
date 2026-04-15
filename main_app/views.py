from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.cache import never_cache
from .models import Customer
from decimal import Decimal

@never_cache
def dashboard_view(request):
    """نمایش داشبورد عمومی"""
    return render(request, 'dashboard.html')

@never_cache
def api_dashboard_data(request):
    """API دریافت اطلاعات برای داشبورد"""
    customers = Customer.objects.all().order_by('-start_date')
    
    data = []
    total_usd = Decimal('0')
    total_commission_usd = Decimal('0')
    total_afn = Decimal('0')
    total_commission_afn = Decimal('0')
    
    for c in customers:
        item = {
            'id': c.id,
            'name': c.name,
            'start_date': c.start_date.strftime('%Y/%m/%d'),
            'sponsor_amount_usd': float(c.sponsor_amount_usd),
            'sponsor_amount_afn': float(c.sponsor_amount_afn),
            'commission_usd': float(c.commission_usd),
            'commission_afn': float(c.commission_afn),
            'usd_rate': float(c.usd_to_afn_rate),
        }
        data.append(item)
        
        total_usd += c.sponsor_amount_usd
        total_commission_usd += c.commission_usd
        total_afn += c.sponsor_amount_afn
        total_commission_afn += c.commission_afn
    
    return JsonResponse({
        'customers': data,
        'summary': {
            'total_sponsor_usd': float(total_usd),
            'total_sponsor_afn': float(total_afn),
            'total_commission_usd': float(total_commission_usd),
            'total_commission_afn': float(total_commission_afn),
        }
    })