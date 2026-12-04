from django.db import models
from product.models import Product
from shared.models import TimeStampMixin
from django.contrib.auth.models import User

class ProductReview(TimeStampMixin):
    user = models.ForeignKey(
        to = User,
        on_delete=models.CASCADE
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
        ]
    )

    comment = models.TextField()

    def __str__(self):
        return f"{self.user.username} - {self.product.product_name}"
