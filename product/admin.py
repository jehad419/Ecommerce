from django.contrib import admin
from .models import Category, Product, ProductVariant ,ProductImg

admin.site.register(Category)
admin.site.register(Product)
admin.site.register(ProductVariant)
admin.site.register(ProductImg)
