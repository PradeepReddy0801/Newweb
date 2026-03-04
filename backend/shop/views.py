from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from django.utils.text import slugify
import random
import string

from .models import Category, Product, Order, OrderItem, Customer, Cart, CartItem
from .serializers import (
    CategorySerializer, ProductSerializer, OrderSerializer,
    CartSerializer, CustomerSerializer
)
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny


class CategoryViewSet(viewsets.ModelViewSet):
    """API endpoint for product categories"""
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]


class ProductViewSet(viewsets.ModelViewSet):
    """API endpoint for products with filtering and search"""
    queryset = Product.objects.filter(is_active=True)
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['category', 'brand', 'condition']
    search_fields = ['name', 'description', 'model_number']
    ordering_fields = ['price', 'created_at', 'name']
    ordering = ['-created_at']

    @action(detail=False, methods=['get'])
    def featured(self, request):
        """Get featured products"""
        featured_products = Product.objects.filter(is_active=True)[:10]
        serializer = self.get_serializer(featured_products, many=True)
        return Response(serializer.data)


class CartViewSet(viewsets.ModelViewSet):
    """API endpoint for shopping cart"""
    serializer_class = CartSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Cart.objects.filter(user=self.request.user)

    def get_object(self):
        cart, _ = Cart.objects.get_or_create(user=self.request.user)
        return cart

    def retrieve(self, request, *args, **kwargs):
        """Get user's cart"""
        cart = self.get_object()
        serializer = self.get_serializer(cart)
        return Response(serializer.data)

    @action(detail=False, methods=['post'])
    def add_item(self, request):
        """Add item to cart"""
        product_id = request.data.get('product_id')
        quantity = request.data.get('quantity', 1)

        try:
            product = Product.objects.get(id=product_id)
            cart, _ = Cart.objects.get_or_create(user=request.user)
            
            cart_item, created = CartItem.objects.get_or_create(
                cart=cart, product=product,
                defaults={'quantity': quantity}
            )
            
            if not created:
                cart_item.quantity += quantity
                cart_item.save()

            serializer = self.get_serializer(cart)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Product.DoesNotExist:
            return Response({'error': 'Product not found'}, status=status.HTTP_404_NOT_FOUND)

    @action(detail=False, methods=['post'])
    def remove_item(self, request):
        """Remove item from cart"""
        cart_item_id = request.data.get('cart_item_id')

        try:
            cart_item = CartItem.objects.get(id=cart_item_id, cart__user=request.user)
            cart_item.delete()
            
            cart = Cart.objects.get(user=request.user)
            serializer = self.get_serializer(cart)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except CartItem.DoesNotExist:
            return Response({'error': 'Cart item not found'}, status=status.HTTP_404_NOT_FOUND)

    @action(detail=False, methods=['post'])
    def update_item(self, request):
        """Update quantity of item in cart"""
        cart_item_id = request.data.get('cart_item_id')
        quantity = request.data.get('quantity', 1)

        try:
            cart_item = CartItem.objects.get(id=cart_item_id, cart__user=request.user)
            cart_item.quantity = quantity
            cart_item.save()

            cart = Cart.objects.get(user=request.user)
            serializer = self.get_serializer(cart)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except CartItem.DoesNotExist:
            return Response({'error': 'Cart item not found'}, status=status.HTTP_404_NOT_FOUND)

    @action(detail=False, methods=['post'])
    def clear(self, request):
        """Clear entire cart"""
        cart, _ = Cart.objects.get_or_create(user=request.user)
        cart.cartitem_set.all().delete()
        
        serializer = self.get_serializer(cart)
        return Response(serializer.data, status=status.HTTP_200_OK)


class OrderViewSet(viewsets.ModelViewSet):
    """API endpoint for orders"""
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user)

    @action(detail=False, methods=['post'])
    def create_from_cart(self, request):
        """Create order from shopping cart"""
        try:
            cart = Cart.objects.get(user=request.user)
            cart_items = CartItem.objects.filter(cart=cart)

            if not cart_items.exists():
                return Response({'error': 'Cart is empty'}, status=status.HTTP_400_BAD_REQUEST)

            # Generate order number
            order_number = f"ORD-{''.join(random.choices(string.ascii_uppercase + string.digits, k=10))}"

            # Calculate totals
            total_amount = sum(item.product.price * item.quantity for item in cart_items)
            tax = total_amount * 0.1  # 10% tax
            shipping_cost = 50  # Fixed shipping

            # Create order
            order = Order.objects.create(
                user=request.user,
                order_number=order_number,
                total_amount=total_amount,
                tax=tax,
                shipping_cost=shipping_cost,
                shipping_address=request.data.get('address', ''),
                shipping_city=request.data.get('city', ''),
                shipping_state=request.data.get('state', ''),
                shipping_zip=request.data.get('zip_code', ''),
            )

            # Create order items
            for cart_item in cart_items:
                OrderItem.objects.create(
                    order=order,
                    product=cart_item.product,
                    quantity=cart_item.quantity,
                    price=cart_item.product.price
                )

            # Clear cart
            cart_items.delete()

            serializer = self.get_serializer(order)
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        except Cart.DoesNotExist:
            return Response({'error': 'Cart not found'}, status=status.HTTP_404_NOT_FOUND)


class GuestCheckoutView(APIView):
    """Allow a guest to create an order (Cash on Delivery) without authentication.
    Expects JSON: { name, email, phone, address, city, state, zip_code, items: [{product_id, quantity}], payment_method }
    """
    permission_classes = [AllowAny]

    def post(self, request):
        data = request.data
        items = data.get('items', [])
        if not items:
            return Response({'error': 'No items provided'}, status=status.HTTP_400_BAD_REQUEST)

        # Generate order number
        order_number = f"GUEST-{''.join(random.choices(string.ascii_uppercase + string.digits, k=10))}"

        total_amount = 0
        order_items = []
        for it in items:
            try:
                product = Product.objects.get(id=it.get('product_id'))
            except Product.DoesNotExist:
                return Response({'error': f"Product {it.get('product_id')} not found"}, status=status.HTTP_404_NOT_FOUND)
            qty = int(it.get('quantity', 1))
            total_amount += float(product.price) * qty
            order_items.append({'product': product, 'quantity': qty, 'price': product.price})

        tax = total_amount * 0.0  # keep 0 for guest orders (or adjust)
        shipping_cost = 0

        order = Order.objects.create(
            user=None,
            order_number=order_number,
            total_amount=total_amount,
            tax=tax,
            shipping_cost=shipping_cost,
            shipping_address=data.get('address', ''),
            shipping_city=data.get('city', ''),
            shipping_state=data.get('state', ''),
            shipping_zip=data.get('zip_code', ''),
            status='pending'
        )

        for oi in order_items:
            OrderItem.objects.create(
                order=order,
                product=oi['product'],
                quantity=oi['quantity'],
                price=oi['price']
            )

        serializer = OrderSerializer(order)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
