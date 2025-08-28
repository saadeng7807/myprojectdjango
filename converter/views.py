from django.shortcuts import render
import requests
from .models import ConversaionHistory
from django.conf import settings
# Create your views here.
def convert_currency(request):
    api_key = "97d18da1e4c1482a46b2d9e9"  # استبدل بمفتاح API الخاص بك من exchangerate-api
    api_url = f"https://v6.exchangerate-api.com/v6/{api_key}/latest/USD"
    
    currencies = ['USD', 'EUR', 'GBP', 'JPY', 'CAD', 'AUD', 'SAR']  # قائمة العملات
    
    if request.method == 'POST':
        amount = float(request.POST.get('amount', 0))
        from_currency = request.POST.get('from_currency')
        to_currency = request.POST.get('to_currency')
        
        # جلب أسعار الصرف
        response = requests.get(api_url)
        data = response.json()
        
        if response.status_code == 200 and data['result'] == 'success':
            rates = data['conversion_rates']
            if from_currency != 'USD':
                amount_in_usd = amount / rates[from_currency]
            else:
                amount_in_usd = amount
            converted_amount = amount_in_usd * rates[to_currency]
            
            # حفظ السجل
            ConversaionHistory.objects.create(
                amount=amount,
                from_currancy=from_currency,
                to_currancy=to_currency,
                converted_amount=converted_amount
            )
            
            context = {
                'currencies': currencies,
                'amount': amount,
                'from_currency': from_currency,
                'to_currency': to_currency,
                'converted_amount': round(converted_amount, 2),
                'history': ConversaionHistory.objects.all().order_by('-date')[:5]
            }
        else:
            context = {
                'currencies': currencies,
                'error': 'فشل في جلب أسعار الصرف. حاول لاحقًا.'
            }
    else:
        context = {
            'currencies': currencies,
            'history': ConversaionHistory.objects.all().order_by('-date')[:5]
        }
    
    return render(request, 'convert/index.html', context)



