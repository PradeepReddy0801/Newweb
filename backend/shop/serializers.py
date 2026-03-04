from rest_framework import serializers
from .models import Category, Product, Order, OrderItem, Customer, Cart, CartItem


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'description', 'image']


class ProductSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    # override image field to provide usable URLs
    image = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = [
            'id', 'category', 'category_name', 'name', 'description', 
            'price', 'model_number', 'brand', 'condition', 'stock', 
            'sku', 'image', 'is_active', 'created_at'
        ]

    def get_image(self, obj):
        """Return a usable URL for the product image.
        If the stored value happens to be an external link (as when we
        populated using the stock image scripts) it will be returned as-is
        without prepending MEDIA_URL.  Otherwise fall back to the normal
        ImageField behaviour and include the full URI when a request is
        available (DRF default).
        """
        if not obj.image:
            return None

        # obj.image.url will include MEDIA_URL prefix; this becomes
        # problematic when the actual value is a URL string that gets
        # percent-encoded (``https%3A``) and therefore serves an incorrect
        # path.  Detect that case and decode it.
        url = obj.image.url
        from django.conf import settings
        import urllib.parse

        media_prefix = settings.MEDIA_URL
        if url.startswith(media_prefix):
            raw = url[len(media_prefix):]
            # if the raw portion looks like a percent-encoded http(s) link,
            # decode it and return directly
            if raw.startswith('http') or raw.startswith('https') or raw.startswith('http%3A') or raw.startswith('https%3A'):
                decoded = urllib.parse.unquote(raw)
                # sometimes only the colon was encoded; ensure we have the
                # proper "//" after the scheme
                if decoded.startswith('https:/') and not decoded.startswith('https://'):
                    decoded = decoded.replace('https:/', 'https://', 1)
                elif decoded.startswith('http:/') and not decoded.startswith('http://'):
                    decoded = decoded.replace('http:/', 'http://', 1)
                return decoded

        # otherwise use normal resolver, building absolute URI if context
        request = self.context.get('request')
        if request:
            return request.build_absolute_uri(url)
        return url


class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)

    class Meta:
        model = OrderItem
        fields = ['id', 'product', 'product_name', 'quantity', 'price']


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    username = serializers.CharField(source='user.username', read_only=True)

    class Meta:
        model = Order
        fields = [
            'id', 'order_number', 'username', 'status', 'total_amount',
            'tax', 'shipping_cost', 'shipping_address', 'shipping_city',
            'shipping_state', 'shipping_zip', 'items', 'created_at'
        ]


class CartItemSerializer(serializers.ModelSerializer):
    product_details = ProductSerializer(source='product', read_only=True)

    class Meta:
        model = CartItem
        fields = ['id', 'product', 'product_details', 'quantity']


class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(source='cartitem_set', many=True, read_only=True)

    class Meta:
        model = Cart
        fields = ['id', 'items', 'updated_at']


class CustomerSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.CharField(source='user.email', read_only=True)

    class Meta:
        model = Customer
        fields = ['id', 'username', 'email', 'phone', 'address', 'city', 'state', 'zip_code', 'country']
