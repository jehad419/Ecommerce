from django.db import models
from shared.models import TimeStampMixin
from django.contrib.auth.models import User 
from account.models import CustomerAddress
from product.models import ProductVariant

class Order(TimeStampMixin):
    STATUS_CHOICES=[
        ('pending','PENDING'),
        ('paid','PAID'),
        ('shipped','SHIPPED'),
        ('deliver','DELIVER'),
        ('cancelled','CANCELLED')
    ]
    user = models.ForeignKey(
        to=User,
        on_delete=models.PROTECT,
        related_name='order'
    )
    address = models.ForeignKey(
        to=CustomerAddress,
        on_delete=models.PROTECT

    )
    status = models.CharField(choices=STATUS_CHOICES)
    total_amount = models.DecimalField(max_digits=10,decimal_places=2)

class OrderItem(TimeStampMixin):
    order = models.ForeignKey(
        to=Order,
        on_delete=models.CASCADE
    )
    variant = models.ForeignKey(
        to=ProductVariant,
        on_delete=models.PROTECT,
    )
    price = models.PositiveIntegerField()
    quantity = models.PositiveIntegerField(default=1)