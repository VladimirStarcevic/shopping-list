from rest_framework import generics
from .models import Product, Order
from .serializers import ProductSerializer, OrderSerializer


# Create your views here.
class ProductListView(generics.ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class OrderItemsView(generics.ListCreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer