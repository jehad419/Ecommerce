from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Cart, CartItem
from product.models import ProductVariant
from account.models import Customer


@login_required
def add_to_cart(request, variant_id):

    variant = get_object_or_404(ProductVariant, id=variant_id)

    customer = get_object_or_404(
        Customer,
        user=request.user
    )

    cart, created = Cart.objects.get_or_create(
        user=customer
    )

    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        variant=variant,
        defaults={'quantity': 1}
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    messages.success(request, "Product added to cart successfully!")

    return redirect('product_list')