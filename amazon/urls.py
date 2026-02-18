from django.urls import path
from .import views

urlpatterns = [
    path("", views.product_list,name="product_list"),
    path("product/<int:id>/",views.product_detail,name='product_detail'),
    path("add/<int:id>/",views.add_to_cart,name='add_to_cart'),
    path("cart/",views.cart,name='cart'),

    path("increase/<int:id>/",views.increase,name='increase'),
    path("decrease/<int:id>/",views.decrease,name='decrease'),
    path("remove/<int:id>/",views.remove,name='remove'),

    path("register/",views.register,name='register'),
    path("login/",views.user_login,name='login'),
    path("logout",views.logout,name='logout'),
    path("checkout/",views.checkout,name='checkout'),
    path("order_success/",views.order_success,name="order_success"),

    path('api/products',views.products_api),
]
