
from django.db import models


class Category(models.Model):
    name = models.CharField("name", max_length=50)
    slug = models.SlugField("slug", max_length=50, unique=True)
    image = models.ImageField(
        "Image",
        upload_to="categories/",
        blank=True,
        null=True
    )

    class Meta:
        verbose_name = "category"
        verbose_name_plural = "categories"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField("name", max_length=50)
    slug = models.SlugField("slug", max_length=50, unique=True)
    description = models.TextField("description", blank=True)
    price = models.PositiveIntegerField("price")
    in_stock = models.BooleanField("in stock", default=True)
    created_at = models.DateTimeField("added", auto_now_add=True)
    updated_at = models.DateTimeField("updated", auto_now=True)
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        verbose_name="Category",
        related_name="products"
    )
    image = models.ImageField(
        "Images",
        upload_to="categories/",
        blank=True,
        null=True
    )

    class Meta:
        verbose_name = "product"
        verbose_name_plural = "products"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Order(models.Model):
    class Delivery(models.TextChoices):
        NOVA_POSHTA = "np", "Нова Пошта"
        UKRPOSHTA = "ukr", "Укрпошта"
        PICKUP = "pickup", "Самовивіз"

    class Payment(models.TextChoices):
        CARD = "card", "Карткою онлайн"
        COD = "cod", "Накладений платіж"

    class Status(models.TextChoices):
        NEW = "new", "Нове"
        SENT = "sent", "Відправлено"
        DONE = "done", "Виконано"
        CANCELED = "canceled", "Скасовано"

    full_name = models.CharField("ім'я та прізвище", max_length=100)
    phone = models.CharField("телефон", max_length=13)
    delivery = models.CharField(
        "доставка",
        max_length=10,
        choices=Delivery.choices,
        default=Delivery.NOVA_POSHTA
    )
    city = models.CharField("місто", max_length=50)
    delivery_date = models.DateField("дата доставки")
    payment = models.CharField(
        "оплата",
        max_length=10,
        choices=Payment.choices,
        default=Payment.CARD
    )
    promo_code = models.CharField("промокод", max_length=5, blank=True)
    discount = models.PositiveSmallIntegerField("знижка, %", default=0)
    total = models.PositiveIntegerField("сума, грн", default=0)
    status = models.CharField(
        "статус",
        max_length=10,
        choices=Status.choices,
        default=Status.NEW
    )
    created_at = models.DateTimeField("створено", auto_now_add=True)

    class Meta:
        verbose_name = "замовлення"
        verbose_name_plural = "замовлення"
        ordering = ["-created_at"]

    def __str__(self):
        return f"Замовлення №{self.pk}"


class OrderItem(models.Model):
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="items",
        verbose_name="замовлення"
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
        verbose_name="товар"
    )
    price = models.PositiveIntegerField("ціна на момент покупки, грн")
    qty = models.PositiveSmallIntegerField("кількість", default=1)

    class Meta:
        verbose_name = "позиція замовлення"
        verbose_name_plural = "позиції замовлення"

    def __str__(self):
        return f"{self.product} × {self.qty}"

    @property
    def subtotal(self):
        return self.price * self.qty


class Review(models.Model):
    STARS_CHOICES = [(i, "★" * i) for i in range(1, 6)]

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="reviews",
        verbose_name="товар"
    )
    author = models.CharField("автор", max_length=50)
    stars = models.PositiveSmallIntegerField(
        "оцінка",
        choices=STARS_CHOICES,
        default=5
    )
    text = models.TextField("текст")
    created_at = models.DateTimeField("додано", auto_now_add=True)

    class Meta:
        verbose_name = "відгук"
        verbose_name_plural = "відгуки"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.author} про {self.product}: {self.stars}"


class ProductImage(models.Model):
    MAX_PER_PRODUCT = 5

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="gallery",
        verbose_name="товар"
    )
    image = models.ImageField(
        "зображення",
        upload_to="products/gallery/"
    )
    position = models.PositiveSmallIntegerField(
        "порядок",
        default=0
    )

    class Meta:
        verbose_name = "фото в галереї"
        verbose_name_plural = "галерея"
        ordering = ["position", "id"]

    def __str__(self):
        return f"{self.product}: фото {self.pk}"
