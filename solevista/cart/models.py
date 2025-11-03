from django.db import models
from django.contrib.auth.models import User
from products.models import Product


class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    session_key = models.CharField(max_length=40, null=True, blank=True)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        if self.user:
            return f"Cart for {self.user.username}"
        return f"Cart (session: {self.session_key})"

    @property
    def total_price(self):
        try:
            return sum(item.total_price for item in self.items.all())
        except:
            return 0

    @property
    def total_items(self):
        try:
            return sum(item.quantity for item in self.items.all())
        except:
            return 0


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    size = models.CharField(max_length=10, default='M')
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.quantity} x {self.product.name} ({self.size})"

    @property
    def total_price(self):
        try:
            price = self.product.discount_price or self.product.price
            return price * self.quantity
        except:
            return 0

    class Meta:
        unique_together = ['cart', 'product', 'size']