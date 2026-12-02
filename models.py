from django.db import models

class MenuItem(models.Model):
    name = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    category = models.CharField(max_length=60, default="Cafe")
    available = models.BooleanField(default=True)
    def __str__(self):
        return self.name

class Reservation(models.Model):
    VENUES = [(1, "Indiranagar"), (2, "Koramangala"), (3, "HSR Layout")]
    venue = models.PositiveSmallIntegerField(choices=VENUES)
    date = models.DateField()
    slot = models.CharField(max_length=5)
    party_size = models.PositiveSmallIntegerField()
    name = models.CharField(max_length=80)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.name} · {self.date} · {self.get_venue_display()}"

class CustomerReview(models.Model):
    rating = models.PositiveSmallIntegerField()
    text = models.CharField(max_length=600)
    created_at = models.DateTimeField(auto_now_add=True)
    approved = models.BooleanField(default=False)
    def __str__(self):
        return f"{self.rating}/5 · {self.created_at:%Y-%m-%d}"

class Order(models.Model):
    PAYMENT_CHOICES = [("cash", "Cash at pickup"), ("upi", "UPI (demo only)"), ("card", "Card (demo only)")]
    customer_name = models.CharField(max_length=100, blank=True)
    venue = models.PositiveSmallIntegerField(choices=Reservation.VENUES)
    payment_method = models.CharField(max_length=10, choices=PAYMENT_CHOICES, default="cash")
    total = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, default="received")
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"Order #{self.pk} · ₹{self.total}"

class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name="items", on_delete=models.CASCADE)
    menu_item = models.ForeignKey(MenuItem, on_delete=models.PROTECT)
    quantity = models.PositiveSmallIntegerField(default=1)
    unit_price = models.DecimalField(max_digits=8, decimal_places=2)
