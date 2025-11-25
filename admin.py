from django.contrib import admin
from .models import Coffee, Order, OrderItem


@admin.register(Coffee)
class CoffeeAdmin(admin.ModelAdmin):
	list_display = ('name', 'size', 'price')
	search_fields = ('name',)


class OrderItemInline(admin.TabularInline):
	model = OrderItem
	extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
	list_display = ('id', 'customer_name', 'date_ordered', 'total_price')
	inlines = [OrderItemInline]


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
	list_display = ('order', 'coffee', 'quantity')

