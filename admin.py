from django.contrib import admin
from .models import MenuItem, Reservation, CustomerReview, Order, OrderItem

@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "price", "available")
    list_filter = ("category", "available")
    search_fields = ("name",)

@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ("name", "venue", "date", "slot", "party_size", "email")
    list_filter = ("venue", "date")

@admin.register(CustomerReview)
class CustomerReviewAdmin(admin.ModelAdmin):
    list_display = ("rating", "created_at", "approved")
    list_filter = ("approved", "rating")
    actions = ["approve_reviews"]
    @admin.action(description="Approve selected reviews")
    def approve_reviews(self, request, queryset):
        queryset.update(approved=True)

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "venue", "total", "payment_method", "status", "created_at")
    inlines = [OrderItemInline]
