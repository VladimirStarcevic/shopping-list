from django.urls import path
from .views import ProductListView, OrderItemsView

app_name = 'shopping_list'

urlpatterns = [
    path('', ProductListView.as_view(), name='product_list'),
    path('orders/', OrderItemsView.as_view(), name='orders'),
]