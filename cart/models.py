from django.db import models
from shared.models import TimeStampMixin
from account.models import Customer
from product.models import ProductVariant,Product

class Cart(TimeStampMixin):
    user = models.OneToOneField(
        to=Customer,
        on_delete=models.CASCADE,
        related_name='cart'

    )


class CartItem(TimeStampMixin):
    cart = models.ForeignKey(
        to=Cart,
        on_delete=models.CASCADE,
        related_name='items'
    )
    variant = models.ForeignKey(
        to=ProductVariant,
        on_delete=models.CASCADE
    )
    quantity = models.PositiveIntegerField(default=1)

    class Meta:
        unique_together=('cart','variant')
    def __str__(self):
        return f"Cart item - {self.variant.product.product_name} - {self.variant}"