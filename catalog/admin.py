
from django.contrib import admin
from django.utils.html import format_html

from catalog.models import Category, Product, Order, OrderItem, Review, ProductImage


admin.site.site_header = "MyShop Administration"
admin.site.site_title = "MyShop"
admin.site.index_title = "Welcome to MyShop"


def image_tag(image):
    if not image:
        return "-"

    return format_html(
        '<img src="{}" width="50" height="50" style="object-fit: cover;" />',
        image.url
    )


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'photo')
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ('photo',)
    fields = ('name', 'slug', 'image', 'photo')

    @admin.display(description='Image')
    def photo(self, obj):
        return image_tag(obj.image)


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1
    max_num = ProductImage.MAX_PER_PRODUCT


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'slug',
        'price',
        'in_stock',
        'created_at',
        'updated_at'
    )
    list_filter = ('in_stock', 'created_at', 'updated_at')
    list_editable = ('price', 'in_stock')
    search_fields = ('name', 'description')
    actions = ['make_not_in_stock']
    inlines = [ProductImageInline]
    save_on_top = True

    fieldsets = [
        ("Main", {
            "classes": ("main",),
            "fields": (
                "name",
                "slug",
                "description",
                "price",
                "in_stock",
                "image"
            )
        }),
        ("Selling", {
            "classes": ("side", "collapse"),
            "fields": ("category",)
        })
    ]

    @admin.action(description='Зняти')
    def make_not_in_stock(self, request, queryset):
        count = queryset.update(in_stock=False)
        self.message_user(
            request,
            f"{count} товарів знято з наявності."
        )


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('product', 'author', 'stars', 'created_at')
    list_filter = ('stars', 'created_at')


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'full_name',
        'phone',
        'total',
        'status',
        'created_at'
    )
    list_filter = ('status', 'delivery', 'payment', 'created_at')
    search_fields = ('full_name', 'phone')


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('order', 'product', 'price', 'qty', 'subtotal')
