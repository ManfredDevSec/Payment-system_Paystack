from django.urls import path
from . import views

urlpatterns = [
    path('pricing/<int:product_id>/', views.pricing, name='pricing'),
    path('payment-success/<int:product_id>/', views.payment_successful, name='payment-success'),
    path('payment-failed/<int:product_id>/', views.payment_failed, name='payment-failed'),
    path('checkout/<int:product_id>/', views.create_paystack_checkout_session, name='checkout-product'),

    path('webhook/paystack/', views.paystack_webhook),
]