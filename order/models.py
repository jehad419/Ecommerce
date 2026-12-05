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
    customer = models.ForeignKey(
        to=User,
        on_delete=models.CASCADE,
        related_name='orders'
    )
    address = models.ForeignKey(
        to=CustomerAddress,
        on_delete=models.PROTECT

    )
    status = models.CharField(choices=STATUS_CHOICES,default='Pending')
    
    @property
    def total_amount(self):
        return sum(item.total_price for item in self.items.all())
    
    def __str__(self):
        return f"Order {self.id} - {self.customer.username} ({self.status})"

class OrderItem(TimeStampMixin):
    order = models.ForeignKey(
        to=Order,
        on_delete=models.CASCADE,
        related_name='items'
    )
    variant = models.ForeignKey(
        to=ProductVariant,
        on_delete=models.PROTECT,
        related_name='order_items'
    )
    price = models.PositiveIntegerField()
    quantity = models.PositiveIntegerField(default=1)

    class Meta:
        verbose_name='Order Item'
        verbose_name_plural='Order Items'
    def __str__(self):
        return f"{self.quantity} x {self.variant} (Order {self.order.id})"
    
    @property
    def total_price(self):
        return self.price * self.quantity