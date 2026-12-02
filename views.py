from decimal import Decimal
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.utils import timezone
from .models import MenuItem, Reservation, CustomerReview, Order, OrderItem

def home(request):
    return render(request, "cafe/home.html", {
        "menu_items": MenuItem.objects.filter(available=True),
        "reviews": CustomerReview.objects.filter(approved=True).order_by("-created_at")[:8],
    })

@require_POST
def cart_add(request, item_id):
    item = get_object_or_404(MenuItem, pk=item_id, available=True)
    cart = request.session.get("cart", {})
    key = str(item.pk)
    cart[key] = min(int(cart.get(key, 0)) + 1, 20)
    request.session["cart"] = cart
    messages.success(request, f"{item.name} added to your cart.")
    return redirect(request.POST.get("next") or "home")

@require_POST
def cart_update(request, item_id, operation):
    cart = request.session.get("cart", {})
    key = str(item_id)
    if operation == "inc":
        cart[key] = min(int(cart.get(key, 0)) + 1, 20)
    elif operation == "dec":
        cart[key] = max(int(cart.get(key, 0)) - 1, 0)
    elif operation == "remove":
        cart.pop(key, None)
    if not cart.get(key):
        cart.pop(key, None)
    request.session["cart"] = cart
    return redirect("home")

@require_POST
def reserve(request):
    try:
        date = timezone.datetime.strptime(request.POST["date"], "%Y-%m-%d").date()
        party_size = int(request.POST["party_size"])
        venue = int(request.POST["venue"])
        if date < timezone.localdate() or not 1 <= party_size <= 12:
            raise ValueError
        Reservation.objects.create(
            venue=venue, date=date, slot=request.POST["slot"],
            party_size=party_size, name=request.POST["name"][:80],
            email=request.POST["email"], phone=request.POST["phone"][:20],
            notes=request.POST.get("notes", "")[:1000],
        )
        messages.success(request, "Your table reservation has been saved.")
    except (KeyError, ValueError, TypeError):
        messages.error(request, "Please check the reservation details and try again.")
    return redirect("/#reserve")

@require_POST
def review(request):
    try:
        rating = int(request.POST.get("rating", "0"))
        text = request.POST.get("text", "").strip()
        if rating not in range(1, 6) or not text or len(text) > 600:
            raise ValueError
        CustomerReview.objects.create(rating=rating, text=text, approved=False)
        messages.success(request, "Thanks! Your review was submitted for approval.")
    except ValueError:
        messages.error(request, "Please select a star rating and enter your review.")
    return redirect("/#reviews")

@require_POST
def coupon(request):
    code = request.POST.get("code", "").upper().strip()
    messages.info(request, f"Coupon {code} is shown in the demo interface. Server-side coupon pricing is not yet enabled.")
    return redirect("/#checkout")

@require_POST
def checkout(request):
    cart = request.session.get("cart", {})
    items = MenuItem.objects.filter(pk__in=cart.keys(), available=True)
    total = sum((item.price * int(cart.get(str(item.pk), 0)) for item in items), Decimal("0.00"))
    if not items or total <= 0:
        messages.error(request, "Your cart is empty.")
        return redirect("/#menu")
    venue = int(request.POST.get("venue", 1))
    method = request.POST.get("method", "cash")
    if method not in ("cash", "upi", "card"):
        method = "cash"
    order = Order.objects.create(venue=venue, payment_method=method, total=total)
    for item in items:
        qty = int(cart.get(str(item.pk), 0))
        if qty:
            OrderItem.objects.create(order=order, menu_item=item, quantity=qty, unit_price=item.price)
    request.session["cart"] = {}
    messages.success(request, f"Order #{order.pk} received. Payment is not processed by this demo.")
    return redirect("home")
