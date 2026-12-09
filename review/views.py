from django.shortcuts import render , redirect
from django.contrib import messages
from product.models import Product
from review.models import Review

def submit_review(request, product_id):

    if request.method == 'POST':

        product = Product.objects.get(id=product_id)

        rating = request.POST.get('rating')
        comment = request.POST.get('comment', '').strip()

        if not rating or not rating.isdigit() or not 1 <= int(rating) <= 5:
            messages.error(request, "Please select a valid rating.")

        elif not comment:
            messages.error(request, "Review comment cannot be empty.")

        else:
            Review.objects.create(
                product=product,
                customer=request.user.customer,
                rating=int(rating),
                comment=comment
            )

            messages.success(request, "Your review has been submitted!")

    return redirect('product_detail', slug=product.slug)
