from django.conf import settings 
import requests
import json

def checkout(payload):
    headers = {
        "Authorization": f"Bearer {settings.PAYSTACK_SECRET_KEY}",
        "Content-Type": "application/json"
    }
    response = requests.post(
        'https://api.paystack.co/transaction/initialize',
        headers=headers,
        json=payload  
    )
    response_data = response.json()
    print("Paystack response:", response_data)  # remove after debugging
    if response_data.get('status') == True:
        return True, response_data['data']['authorization_url']
    else:
        return False, response_data.get('message', 'Failed to initiate payment')