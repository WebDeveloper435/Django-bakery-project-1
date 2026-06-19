from django.urls import path 
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.Signup.as_view(), name='signup'),
    path('login/', views.Login.as_view(), name='login'),
    path('product-detail/<int:pk>/', views.productdetail, name='product-detail'),
    path('logout/', views.logout, name='logout'),
    path('add-to-cart/', views.add_to_cart, name='add-to-cart'),
    path('show-cart/', views.show_cart, name='show-cart'),
    path('plus-cart/', views.plus_cart, name='plus-cart'),
    path('minus-cart/', views.minus_cart, name='minus-cart'),
    path('remove-cart/', views.remove_cart, name='remove-cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('order/', views.order, name='order'),
    path('search/', views.search, name='search'),
      
]