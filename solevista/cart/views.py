from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib import messages
from .models import Cart, CartItem
from products.models import Product, ProductSize


def get_cart(request):
    try:
        if request.user.is_authenticated:
            cart, created = Cart.objects.get_or_create(user=request.user)
        else:
            # For anonymous users, use session
            if not request.session.session_key:
                request.session.create()
            session_key = request.session.session_key
            cart, created = Cart.objects.get_or_create(session_key=session_key)
        return cart
    except:
        return None


def cart_detail(request):
    cart = get_cart(request)
    if not cart:
        # Create empty cart if none exists
        if request.user.is_authenticated:
            cart = Cart.objects.create(user=request.user)
        else:
            if not request.session.session_key:
                request.session.create()
            cart = Cart.objects.create(session_key=request.session.session_key)

    context = {
        'cart': cart,
    }
    return render(request, 'cart/cart_detail.html', context)


def add_to_cart(request):
    if request.method == 'POST':
        try:
            product_id = request.POST.get('product_id')
            size = request.POST.get('size', 'M')  # Default size if not provided
            quantity = int(request.POST.get('quantity', 1))

            product = get_object_or_404(Product, id=product_id)
            cart = get_cart(request)

            if not cart:
                if request.user.is_authenticated:
                    cart = Cart.objects.create(user=request.user)
                else:
                    if not request.session.session_key:
                        request.session.create()
                    cart = Cart.objects.create(session_key=request.session.session_key)

            # Check if item already exists in cart with same size
            cart_item, created = CartItem.objects.get_or_create(
                cart=cart,
                product=product,
                size=size,
                defaults={'quantity': quantity}
            )

            if not created:
                cart_item.quantity += quantity
                cart_item.save()
                messages.success(request, f'Updated quantity of {product.name} in your cart!')
            else:
                messages.success(request, f'Added {product.name} to your cart!')

            # If it's an AJAX request (for dynamic updates)
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({
                    'success': True,
                    'cart_count': cart.items.count(),
                    'message': f'Added {product.name} to cart!'
                })

            # Redirect to the same page or cart page
            next_url = request.POST.get('next', 'product_list')
            if next_url == 'cart_detail':
                return redirect('cart_detail')
            else:
                return redirect('product_list')

        except Exception as e:
            messages.error(request, 'There was an error adding the product to your cart.')
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({'success': False, 'error': str(e)})
            return redirect('product_list')


def remove_from_cart(request, item_id):
    try:
        cart = get_cart(request)
        cart_item = get_object_or_404(CartItem, id=item_id, cart=cart)
        product_name = cart_item.product.name
        cart_item.delete()
        messages.success(request, f'Removed {product_name} from your cart!')
    except:
        messages.error(request, 'There was an error removing the item from your cart.')

    return redirect('cart_detail')


def update_cart_item(request, item_id):
    if request.method == 'POST':
        try:
            cart = get_cart(request)
            cart_item = get_object_or_404(CartItem, id=item_id, cart=cart)
            quantity = int(request.POST.get('quantity', 1))

            if quantity > 0:
                cart_item.quantity = quantity
                cart_item.save()
                messages.success(request, f'Updated quantity of {cart_item.product.name}!')
            else:
                cart_item.delete()
                messages.success(request, f'Removed {cart_item.product.name} from your cart!')
        except:
            messages.error(request, 'There was an error updating your cart.')

        return redirect('cart_detail')