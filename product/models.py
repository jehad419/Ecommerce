from django.db import models
from shared.models import TimeStampMixin

class Category(TimeStampMixin):
    category_name = models.CharField(
        max_length=100
    )
    slug = models.SlugField(
        max_length=100,
        unique=True
    )
    def __str__(self):
        return self.category_name

class Product(TimeStampMixin):
    product_name = models.CharField(
        max_length=255
    )
    product_category = models.ForeignKey(
        to=Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='products'
    )
    slug = models.SlugField(
        max_length=255,
        unique=True
    )
    summary = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=10,decimal_places=2)
    stripe_product_id = models.CharField(max_length=200,null=True,blank=True)
    stripe_price_id = models.CharField(max_length=200,null=True,blank=True)

    def __str__(self):
        return self.product_name
    

class ProductVariant(TimeStampMixin):
    product = models.ForeignKey(
        to=Product,
        on_delete=models.CASCADE,
        related_name='variants'
    )
    name = models.CharField(max_length=255)
    color = models.CharField(max_length=20)
    stock = models.PositiveIntegerField(default=0)
    def __str__(self):
        return f"{self.product.product_name} - {self.name} - {self.color}"
    
class ProductImg(TimeStampMixin):
    image = models.ImageField(upload_to='product_img/')
    variant = models.ForeignKey(
        to=ProductVariant,
        on_delete=models.CASCADE,
        related_name='product_img'
    )

    def __str__(self):
        return f"Image of {self.variant.name}"