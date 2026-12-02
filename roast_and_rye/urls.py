from django.contrib import admin
from django.urls import path
from cafe import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("cart/add/<int:item_id>/", views.cart_add, name="cart_add"),
    path("cart/update/<int:item_id>/<str:operation>/", views.cart_update, name="cart_update"),
    path("checkout/coupon/", views.coupon, name="coupon"),
    path("checkout/", views.checkout, name="checkout"),
    path("reservations/", views.reserve, name="reserve"),
    path("reviews/", views.review, name="review"),
]
