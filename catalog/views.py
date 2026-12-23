import csv
from html import escape
from urllib.parse import unquote

from django.middleware.csrf import get_token
from django.http import HttpResponse, JsonResponse, Http404
from django.shortcuts import render

from catalog.data import CATEGORIES, PRODUCTS
from catalog.models import Category, Product, Review
from catalog.forms import SearchForm, FeedbackForm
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
    form = SearchForm(request.GET or None)

    products = Product.objects.all()

    if form.is_valid():
        data = form.cleaned_data

        q = data.get("q")
        categories = data.get("category")
        min_price = data.get("min_price")
        max_price = data.get("max_price")
        in_stock = data.get("in_stock")
        sort = data.get("sort")
        order = data.get("order")

        if q:
            products = products.filter(name__icontains=q)

        if categories:
            products = products.filter(category__slug__in=categories)

        if min_price is not None:
            products = products.filter(price__gte=min_price)

        if max_price is not None:
            products = products.filter(price__lte=max_price)

        if in_stock:
            products = products.filter(in_stock=True)

        if sort == "name":
            products = products.order_by("name")
        else:
            products = products.order_by("price")

        if order == "desc":
            products = products.reverse()

    return render(
        request,
        "catalog/product_list.html",
        {
            "products": products,
            "form": form,
            "q": form.data.get("q", "") if form.is_bound else "",
        }
    )

def request_info(request):
    return HttpResponse(f"{request.method}, {request.path}, {request.get_full_path()}")


def search(request):
    form = SearchForm(request.GET or None)
    results = PRODUCTS

    if form.is_valid():
        data = form.cleaned_data

        q = data.get("q")
        categories = data.get("category")
        min_price = data.get("min_price")
        max_price = data.get("max_price")
        in_stock = data.get("in_stock")
        sort = data.get("sort")
        order = data.get("order")

        if q:
            results = [
                p for p in results
                if q.lower() in p["name"].lower()
            ]

        if categories:
            results = [
                p for p in results
                if p["category"] in categories
            ]

        if min_price is not None:
            results = [
                p for p in results
                if p["price"] >= min_price
            ]

        if max_price is not None:
            results = [
                p for p in results
                if p["price"] <= max_price
            ]

        if in_stock:
            results = [
                p for p in results
                if p["in_stock"]
            ]

        if sort == "name":
            results = sorted(results, key=lambda p: p["name"])
        else:
            results = sorted(results, key=lambda p: p["price"])

        if order == "desc":
            results.reverse()

    items = "".join(
        f"<li>{escape(p['name'])} - {p['price']} грн</li>"
        for p in results
    )

    return HttpResponse(
        f"<h1>Catalog</h1>"
        f"<p>Search query: {escape(form.data.get('q', '') if form.is_bound else '')}</p>"
        f"<ul>{items}</ul>"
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