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
    