from django.contrib import admin

from catalog.models import Category, Product, Review


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'price', 'in_stock', 'сreated_at', 'updated_at')
    list_filter = ('in_stock', 'сreated_at', 'updated_at')
    list_editable = ('price', 'in_stock')
    search_fields = ('name', 'description')
    actions = ['make_not_in_stock']

    @admin.action(description='Зняти')
    def make_not_in_stock(self, request, queryset):
        count = queryset.update(in_stock=False)
        self.message_user(request, f"{count} товарів знято з наявності.")


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('product', 'author', 'stars', 'created_at')
    list_filter = ('stars', 'created_at')
