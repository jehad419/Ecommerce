from django.shortcuts import render
from product.models import Product , Category
from django.db.models import Q , Count

def product_list(request):
    query = request.GET.get('q','').strip()
    category_slug = request.GET.getlist('category')
    sort_by = request.GET.get('sort','').strip()

    products = Product.objects.select_related('product_category').prefetch_related('variants__product_img','reviews').all()

    #Query
    if query:
        products = products.filter(
            Q(product_name__icontains=query) |
            Q(product_category__icontains=query) |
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
    if sort_by == 'price_low':
        products = products.order_by('price')
    elif sort_by == 'price_high':
        products = products.order_by('-price')
    elif sort_by == 'newest':
        products = products.order_by('created_at')
    else:
        products = products.order_by('-created_at')
    
    categories = Category.objects.annotate(products_count=Count('products'))
    
    print("CATEGORY SLUG:", category_slug)
    print("CONTEXT CHECK:", category_slug)
    context = {
        'products':products,
        'categories':categories,
        'selected_categories':selected_categories,
        'selected_category_slug': category_slug,
        'query':query,
        'sort_by':sort_by,
        'total_count':products.count(),
        
    }

    return render(request,"product_list.html",context)