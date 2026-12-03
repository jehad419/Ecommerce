from django.db import models
from shared.models import TimeStampMixin
from django.contrib.auth.models import User
from product.models import ProductVariant,Product

class Cart(TimeStampMixin):
    user = models.OneToOneField(
        to=User,
        on_delete=models.CASCADE,
        related_name='cart'

    )


class CartItem(TimeStampMixin):
    cart = models.ForeignKey(
        to=Cart,
        on_delete=models.CASCADE,
        related_name='item'
    )
    product = models.ForeignKey(
        to=Product,
        on_delete=models.CASCADE
    )
    variant = models.ForeignKey(
        to=ProductVariant,
        on_delete=models.CASCADE
    )
    quantity = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.product.product_name} - {self.variant}"