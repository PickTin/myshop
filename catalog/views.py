
import csv
from html import escape
from urllib.parse import quote, unquote

from django.middleware.csrf import get_token
from django.http import HttpResponse, JsonResponse, Http404
from catalog.data import CATEGORIES, PRODUCTS
from django.shortcuts import render
from catalog.models import Category, Product, Review
from .models import Product

REVIEWS = {
    1: [
        ("Андрій", 5, "Камера супер, батарея тримає два дні"),
        ("Ірина", 4, "Трохи важкий")
    ],
    5: [
        ("Максим", 5, "Для метро — ідеально")
    ],
}

PROMO_CODES = {"BLK10": 10, "NEW05": 5}


# Create your views here.
def home(request):
    in_stock = Product.objects.filter(in_stock=True)
    context = {
        "categories": Category.objects.all(),
        "products_count": Product.objects.count(),
        "in_stock_count": in_stock.count(),
        "cheapest": Product.objects.order_by("price").first(),

    }

    return render(
        request,
        "catalog/home.html",
        context
    )

def about(request):
    return HttpResponse("About Us")


def contacts(request):
    html = "<h1>Contacts</h1><p>Phone: +380 999 999 99</p>"
    return HttpResponse(html)


def delivery(request):
    html = "<h1>Delivery</h1><p>NovaPoshta</p>"
    return HttpResponse(html)



def product_list(request):
    q = request.GET.get("q", "").strip()

    products = Product.objects.all()

    if q:
        products = products.filter(name__icontains=q)

    return render(
        request,
        "catalog/product_list.html",
        {
            "products": products,
            "q": q,
        }
    )

def request_info(request):
    return HttpResponse(f"{request.method}, {request.path}, {request.get_full_path()}")


# /search/?q=jbl&category=phones&category=audio&max_price=10000&sort=price
def search(request):
    q = request.GET.get("q", "").strip()
    categories = request.GET.getlist("category")
    max_price = request.GET.get("max_price")
    min_price = request.GET.get("min_price")
    in_stock = request.GET.get("in_stock")
    sort = request.GET.get("sort", "price")
    order = request.GET.get("order", "asc")

    results = PRODUCTS

    if q:
        results = [p for p in results if q.lower() in p["name"].lower()]

    if categories:
        results = [p for p in results if p["category"] in categories]

    if max_price:
        results = [p for p in results if p["price"] <= int(max_price)]

    if min_price:
        results = [p for p in results if p["price"] >= int(min_price)]

    if in_stock == "1":
        results = [p for p in results if p["in_stock"] == True]

    if sort == "name":
        results = sorted(results, key=lambda p: p["name"])
    else:
        results = sorted(results, key=lambda p: p["price"])

    if order == "desc":
        results.reverse()

    items = ""
    for p in results:
        items += f"<li>{p['name']} - {p['price']} uah</li>"

    return HttpResponse(
        f"<h1>Catalog</h1> <p>Search query: {escape(q)}</p> <ul>{items}</ul>"
    )


def feedback(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        message = request.POST.get("message", "").strip()
        if not name or not message:
            return HttpResponse("Please fill in all fields")
        return HttpResponse(f"Name: {name}, Message: {message}")

    token = get_token(request)
    form = f"""
        <h1>Зворотний зв'язок</h1>
        <form method="post">
        <input type="hidden" name="csrfmiddlewaretoken" value="{token}">
        <input name="name" placeholder="Ваше ім'я">
        <textarea name="message" placeholder="Повідомлення"></textarea>
        <button>Надіслати</button>
        </form>"""
    return HttpResponse(form)


def last_search(request):
    q = request.COOKIES.get("last_search")
    if q is None:
        return HttpResponse("Ви ще нічого не шукали")
    return HttpResponse(f"Минулого разу ви шукали: {escape(unquote(q))}")


def api_products(request):
    category = request.GET.get("category")
    max_price = request.GET.get("max_price")

    products = PRODUCTS

    if category:
        products = [p for p in products if p["category"] == category]

    if max_price:
        products = [p for p in products if p["price"] <= int(max_price)]

    data = {"count": len(products), "products": products}
    return JsonResponse(data, json_dumps_params={"ensure_ascii": False, "indent": 4})


def api_stats(request):
    prices = [p["price"] for p in PRODUCTS]

    data = {
        "count": len(PRODUCTS),
        "min_price": min(prices),
        "max_price": max(prices),
        "average_price": round(sum(prices) / len(prices), 2)
    }

    return JsonResponse(data, json_dumps_params={"ensure_ascii": False, "indent": 4})


def price_csv(request):
    response = HttpResponse(
        content_type="text/csv; charset=utf-8",
        headers={"Content-Disposition": 'attachment; filename="prices.csv"'},
    )
    response.write("\ufeff")  # BOM, щоб Excel правильно показав кирилицю
    writer = csv.writer(response, delimiter=";")
    writer.writerow(["Товар", "Категорія", "Ціна, грн"])

    category = request.GET.get("category")
    products = PRODUCTS

    if category:
        products = [p for p in products if p["category"] == category]

    for p in products:
        writer.writerow([p["name"], CATEGORIES[p["category"]], p["price"]])
    return response


def get_product_or_404(product_id):
    for p in PRODUCTS:
        if p["id"] == product_id:
            return p
    raise Http404(f"Товар {product_id} не знайдено")


def product_detail(request, product_id):
    product = get_product_or_404(product_id)

    return HttpResponse(
        f"<h1>{product['name']}</h1>"
        f"<p>Ціна: {product['price']}</p>"
    )


# products/1/reviews
def product_reviews(request, product_id):
    product = get_product_or_404(product_id)
    reviews = REVIEWS.get(product_id, [])

    if not reviews:
        return HttpResponse("Відгуків поки немає")

    items = "".join(
        f"<li>{author}: {stars} stars - {text}</li>"
        for author, stars, text in reviews
    )

    return HttpResponse(
        f"<h1>Відгуки про {product['name']}</h1><ul>{items}</ul>"
    )


def product_detail(request, product_id):
    product = get_product_or_404(product_id)

    return render(
        request,
        "catalog/product_detail.html",
        {"product": product}
    )


def product_reviews(request, product_id):
    product = get_product_or_404(product_id)
    reviews = REVIEWS.get(product_id, [])

    return render(
        request,
        "catalog/product_reviews.html",
        {"product": product, "reviews": reviews}
    )


def category(request, category_slug):
    pass
def checkout(request):
    error = ""
    success = ""

    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        phone = request.POST.get("phone", "").strip()
        delivery = request.POST.get("delivery", "")
        address = request.POST.get("address", "").strip()
        payment = request.POST.get("payment", "")
        no_callback = request.POST.get("no_callback") == "on"
        agreement = request.POST.get("agreement") == "on"

        if not name or not phone or not address:
            error = "Заповніть усі обов'язкові поля"

        elif not agreement:
            error = "Потрібно погодитися на обробку персональних даних"

        else:
            success = "Замовлення успішно оформлено!"

    return render(
        request,
        "catalog/checkout.html",
        {
            "error": error,
            "success": success,
            "name": request.POST.get("name", ""),
            "phone": request.POST.get("phone", ""),
            "address": request.POST.get("address", ""),
            "delivery": request.POST.get("delivery", "nova_poshta"),
            "payment": request.POST.get("payment", "online"),
            "no_callback": request.POST.get("no_callback") == "on"
            if request.method == "POST" else True,
        }
    )