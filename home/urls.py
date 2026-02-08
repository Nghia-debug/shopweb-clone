from django.urls import path
from . import views
urlpatterns = [
    path('', views.index),
    path('/product', views.product),
    path('/product/<int:id>/', views.detail, name = 'product_detail')
]
# home/product/1
# home/product/2