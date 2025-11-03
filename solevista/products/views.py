from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Product, Category, Brand


def product_list(request):
    # Get all products
    products = Product.objects.filter(in_stock=True)
    categories = Category.objects.all()
    brands = Brand.objects.all()

    # Filtering
    category_slug = request.GET.get('category')
    brand_slug = request.GET.get('brand')
    gender = request.GET.get('gender')
    search_query = request.GET.get('q')

    if category_slug:
        products = products.filter(category__slug=category_slug)
    if brand_slug:
        products = products.filter(brand__slug=brand_slug)
    if gender:
        products = products.filter(gender=gender)
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(brand__name__icontains=search_query)
        )

    # Sorting
    sort = request.GET.get('sort', 'name')
    if sort == 'price_low':
        products = products.order_by('price')
    elif sort == 'price_high':
        products = products.order_by('-price')
    elif sort == 'newest':
        products = products.order_by('-created')
    elif sort == 'featured':
        products = products.filter(featured=True)
    else:
        products = products.order_by('name')

    context = {
        'products': products,
        'categories': categories,
        'brands': brands,
        'current_category': category_slug,
        'current_brand': brand_slug,
        'current_gender': gender,
        'current_sort': sort,
        'search_query': search_query or '',
    }
    return render(request, 'products/product_list.html', context)


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)

    # Get available sizes for this specific product
    available_sizes = product.sizes.filter(quantity__gt=0)

    # Get related products from the same category
    related_products = Product.objects.filter(
        category=product.category
    ).exclude(id=product.id)[:4]

    context = {
        'product': product,
        'available_sizes': available_sizes,
        'related_products': related_products,
    }
    return render(request, 'products/product_detail.html', context)

def category_products(request, slug):
    category = get_object_or_404(Category, slug=slug)
    products = Product.objects.filter(category=category, in_stock=True)

    context = {
        'category': category,
        'products': products,
    }
    return render(request, 'products/category_products.html', context)