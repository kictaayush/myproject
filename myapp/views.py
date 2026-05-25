from django.shortcuts import render, redirect
from .models import Product
from .forms import ProductForm
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import ProductSerializer


def home(request):
    return render(request, 'home.html')

def menu(request):
    items = Product.objects.all()
    return render(request, 'menu.html', {'items': items})

def cart(request):
    cart = request.session.get('cart', {})
    total = 0
    for item in cart.values():
        total += item['price'] * item['qty']
    return render(request, 'cart.html', {'cart': cart, 'total': total })

def add_to_cart(request, id):
    product = Product.objects.get(id=id)
    cart = request.session.get('cart', {})
    if str(id) in cart:
        cart[str(id)]['qty'] += 1
    else:
        cart[str(id)] = {
            'name': product.name,
            'price': float(product.price),
            'qty': 1
        }
    request.session['cart'] = cart
    return redirect('menu')

def increase_qty(request, id):
    cart = request.session.get('cart', {})
    if str(id) in cart:
        cart[str(id)]['qty'] += 1
    request.session['cart'] = cart
    return redirect('cart')

def decrease_qty(request, id):
    cart = request.session.get('cart', {})
    if str(id) in cart:
        if cart[str(id)]['qty'] > 1:
            cart[str(id)]['qty'] -= 1
        else:
            del cart[str(id)]
    request.session['cart'] = cart
    return redirect('cart')

def remove_item(request, id):
    cart = request.session.get('cart', {})
    if str(id) in cart:
        del cart[str(id)]
    request.session['cart'] = cart
    return redirect('cart')

def clear_cart(request):
    request.session['cart'] = {}
    return redirect('cart')

def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('menu')
    else:
        form = ProductForm()
    return render(request, 'add_product.html', {
        'form': form
    })

def update_product(request, id):
    product = Product.objects.get(id=id)
    if request.method == 'POST':
        form = ProductForm(
            request.POST,
            request.FILES,
            instance=product
        )
        if form.is_valid():
            form.save()
            return redirect('menu')
    else:
        form = ProductForm(instance=product)
    return render(request, 'update_product.html', {
        'form': form
    })
    


def delete_product(request, id):
    product = Product.objects.get(id=id)
    product.delete()
    return redirect('menu')

@api_view(['GET'])
def product_list_api(request):
    products = Product.objects.all()
    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def product_detail_api(request, id):
    try:
        product = Product.objects.get(id=id)
    except Product.DoesNotExist:
        return Response(
            {'error': 'Product not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    serializer = ProductSerializer(product)
    return Response(serializer.data)

@api_view(['POST'])
def create_product_api(request):
    serializer = ProductSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )
    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )

@api_view(['PUT'])
def update_product_api(request, id):
    try:
        product = Product.objects.get(id=id)
    except Product.DoesNotExist:
        return Response(
            {'error': 'Product not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    serializer = ProductSerializer(     
        product,
        data=request.data
    )
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )
    
@api_view(['DELETE'])
def delete_product_api(request, id):
    try:
        product = Product.objects.get(id=id)
    except Product.DoesNotExist:
        return Response(
            {'error': 'Product not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    product.delete()
    return Response({
        'message': 'Product deleted successfully'
    })