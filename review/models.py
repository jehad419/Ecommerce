from django.db import models
from product.models import Product
from shared.models import TimeStampMixin
from account.models import Customer
from django.core.validators import MinValueValidator , MaxValueValidator

class Review(TimeStampMixin):
    customer = models.ForeignKey(
        to = Customer,
        on_delete=models.CASCADE,
        related_name='reviews'
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='reviews'
    )

    rating = models.IntegerField(
        choices=[
            (1, '1 Star'),
            (2, '2 Stars'),
            (3, '3 Stars'),
            (4, '4 Stars'),
            (5, '5 Stars')
        ],
        validators=(MinValueValidator(1),MaxValueValidator(5))
    )

    comment = models.TextField(blank=True,null=True)

    def __str__(self):
        return f"{self.customer.username} - {self.product.product_name} ({self.rating}/5)"
