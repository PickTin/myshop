from django.db import migrations
from django.utils.text import slugify
# Дані скопійовано з catalog/data.py (Модуль 7) прямо сюди.
# Міграція не імпортує data.py: той файл ще змінюватиметься, а міграція
# має працювати однаково і сьогодні, і через рік на новому комп'ютері.
CATEGORIES = [("phones", "Смартфони"), ("laptops", "Ноутбуки"), ("audio", "Аудіо")]

PRODUCTS = [
    (1, "phones", "Samsung Galaxy A55", 15999, True,
     "Смартфон з екраном 6,6 дюйма, камерою 50 Мп і батареєю 5000 мА·год, захист IP67"),
    (2, "phones", "Motorola G85", 9499, True,
     "Тонкий смартфон з вигнутим pOLED-екраном 120 Гц і камерою Sony 50 Мп"),
    (3, "laptops", "Lenovo IdeaPad Slim 3", 24999, False,
     "Легкий ноутбук 15,6 дюйма для навчання й роботи, 16 ГБ оперативної пам'яті"),
    (4, "laptops", "ASUS Vivobook 15", 21499, True, ""),
    (5, "audio", "JBL Tune 520BT", 1899, True,
     "Бездротові накладні навушники, до 57 годин роботи без підзарядки"),
    (6, "audio", "JBL Flip 6", 4299, True,
     "Портативна колонка з захистом від води й пилу IP67, 12 годин музики"),
]

REVIEWS = [
    (1, "Андрій", 5, "Камера супер, батарея тримає два дні"),
    (1, "Ірина", 4, "Трохи важкий"),
    (2, "Олег", 5, "Швидкий і легкий"),
    (6, "Марта", 5, "Гучна, бере на пляж"),
]


def load_data(apps, schema_editor):
    # Моделі беремо не через import, а з apps: це їхній стан на момент цієї міграції
    Category = apps.get_model("catalog", "Category")
    Product = apps.get_model("catalog", "Product")
    Review = apps.get_model("catalog", "Review")

    categories = {}
    for slug, name in CATEGORIES:
        categories[slug] = Category.objects.create(slug=slug, name=name)  # Create: INSERT

    for pk, slug, name, price, in_stock, description in PRODUCTS:
        Product.objects.create(
            id=pk,                          # зберігаємо старі номери: /products/3/ не зміниться
            category=categories[slug],      # об'єкт категорії, а не рядок "phones"
            name=name,
            price=price,
            in_stock=in_stock,
            description=description,
            slug=slugify(name),
        )

    for product_id, author, stars, text in REVIEWS:
        Review.objects.create(product_id=product_id, author=author, stars=stars, text=text)


def unload_data(apps, schema_editor):
    # Для відкату: migrate catalog 0002 видалить усе, що створила ця міграція
    Product = apps.get_model("catalog", "Product")
    Category = apps.get_model("catalog", "Category")
    Product.objects.all().delete()      # відгуки підуть разом з товарами (CASCADE)
    Category.objects.all().delete()


class Migration(migrations.Migration):

    dependencies = [
        ("catalog", "0002_review"),
    ]

    operations = [
        migrations.RunPython(load_data, unload_data),
    ]