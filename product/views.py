from django.shortcuts import render , get_object_or_404
from product.models import Product , Category, ProductImg
from django.db.models import Q , Count ,Max , Avg
from decimal import Decimal
def product_list(request):
    query = request.GET.get('q','').strip()
    category_slug = request.GET.getlist('category')
    sort_by = request.GET.get('sort','').strip()
    max_price = request.GET.get('max_price')
    

    products = Product.objects.select_related('product_category').prefetch_related('variants__product_img','reviews').all()

    #Query
    if query:
        products = products.filter(
            Q(product_name__icontains=query) |
            Q(product_category__category_name__icontains=query) |
            Q(description__icontains=query)
        )
    
    #Category filter
    selected_categories = Category.objects.filter(
        slug__in=category_slug
    )
    if category_slug:
        products = products.filter(
            product_category__slug__in=category_slug
        )
    #Sorting
    highest_price = Product.objects.aggregate(
        highest_price = Max('price')
    ) ['highest_price']
    default_price = highest_price / 2
    if max_price and max_price.isdigit():
        products = products.filter(price__lte=max_price)

    if sort_by == 'price_low':
        products = products.order_by('price')
    elif sort_by == 'price_high':
        products = products.order_by('-price')
    elif sort_by == 'newest':
        products = products.order_by('-created_at')
    else:
        products = products.order_by('-created_at')
    
    #Availablitiy Filter
    availability = request.GET.get('availability')
    if availability == 'in_stock':
        products = products.filter(variants__stock__gt=0).distinct()
        
    categories = Category.objects.annotate(products_count=Count('products'))
    

    context = {
        'products':products,
        'categories':categories,
        'selected_categories':selected_categories,
        'selected_category_slug': category_slug,
        'query':query,
        'sort_by':sort_by,
        'total_count':products.count(),
        'highest_price':highest_price,
        'default_price':default_price
        
    }

    return render(request,"product_list.html",context)



def product_detail(request , slug):
    product = get_object_or_404(Product , slug=slug)
    reviews = product.reviews.select_related('customer').all()
    review_info = reviews.aggregate(
        total_reviews=Count('id'),
        average_rating=Avg('rating'))
    product_images = ProductImg.objects.filter(
        variant__product=product)
    
    price = product.price
    discount_price = price * Decimal(1.20)
    context = {
       'product':product,
       'reviews': reviews,
       'review_count': review_info['total_reviews'],
       'average_rating': review_info['average_rating'] or 0,
       'product_images':product_images,
       'discount_price':discount_price
    }
    return render(request , "product_detail.html", context)


def about(request):
    return render(request , "about.html")