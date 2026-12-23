from django import forms


class FeedbackForm(forms.Form):
    name = forms.CharField(label="Ваше ім'я", max_length=50)
    message = forms.CharField(label="Повідомлення", widget=forms.Textarea)



DELIVERY_CHOICES = [
    ("np", "Нова Пошта"),
    ("up", "Укрпошта"),
    ("pickup", "Самовивіз з магазину"),
]

PAYMENT_CHOICES = [
    ("card", "Карткою онлайн"),
    ("cod", "Накладений платіж"),
]


class OrderForm(forms.Form):
    full_name = forms.CharField(label="Ваше ім'я та прізвище", max_length=50)
    phone = forms.CharField(
        label="Телефон", 
        max_length=20, 
        widget=forms.TextInput(attrs={"placeholder": "+380 999 99 99 99"}),
        help_text="Передзвонимо"
        )
    delivery = forms.ChoiceField(label="Спосіб доставки", choices=DELIVERY_CHOICES)
    delivery_data = forms.DateField(label="Дата доставки", widget=forms.DateInput(attrs={"type": "date"}))
    payment = forms.ChoiceField(
        label="Спосіб оплати", 
        choices=PAYMENT_CHOICES, 
        widget=forms.RadioSelect, 
        initial="card")
    no_call = forms.BooleanField(label="Не передзвонювати", required=False, initial=True)
    agree = forms.BooleanField(label="Я погоджуюсь з умовами")

from catalog.models import Category


class SearchForm(forms.Form):
    q = forms.CharField(
        label="Пошук",
        required=False,
        max_length=100,
        widget=forms.TextInput(attrs={
            "placeholder": "Введіть назву товару"
        })
    )

    category = forms.MultipleChoiceField(
        label="Категорії",
        required=False,
        choices=(),
        widget=forms.SelectMultiple
    )

    min_price = forms.IntegerField(
        label="Мінімальна ціна",
        required=False,
        min_value=0
    )

    max_price = forms.IntegerField(
        label="Максимальна ціна",
        required=False,
        min_value=0
    )

    in_stock = forms.BooleanField(
        label="Тільки в наявності",
        required=False
    )

    sort = forms.ChoiceField(
        label="Сортувати за",
        required=False,
        choices=[
            ("price", "Ціною"),
            ("name", "Назвою"),
        ],
        initial="price"
    )

    order = forms.ChoiceField(
        label="Порядок",
        required=False,
        choices=[
            ("asc", "За зростанням"),
            ("desc", "За спаданням"),
        ],
        initial="asc"
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["category"].choices = [
            (category.slug, category.name)
            for category in Category.objects.all()
        ]

    def clean(self):
        cleaned_data = super().clean()

        min_price = cleaned_data.get("min_price")
        max_price = cleaned_data.get("max_price")

        if (
            min_price is not None
            and max_price is not None
            and min_price > max_price
        ):
            raise forms.ValidationError(
                "Мінімальна ціна не може бути більшою за максимальну."
            )

        return cleaned_data
    