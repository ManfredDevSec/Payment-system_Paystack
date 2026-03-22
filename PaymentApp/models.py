from django.db import models
import uuid 
from ProductsApp.models import Product
from django.contrib.auth.models import User

class PurchaseHistory(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    purchase_id = models.CharField(max_length=225, default=uuid.uuid4())
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    purchase_status = models.BooleanField(default=False)
    date = models.DateTimeField(auto_now_add=True)