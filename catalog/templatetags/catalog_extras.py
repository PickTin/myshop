from django import template

register = template.Library()

@register.filter
def ukr_plural(count, forms):
    #forms = "товар,товари,товарів"
    one, few, many = forms.split(",")
    n = abs(int(count))
    if n % 10 == 1 and n % 100 != 11:
        word = one
    elif 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14:
        word = few
    else:
        word = many
    return f"{count} {word}"


@register.filter
def uah(value):
    """15999 → «15 999 грн». Пробіл між тисячами, як пишуть ціни в Україні."""
    try:
        number = int(value)
    except (TypeError, ValueError):
        return value  # не число: повертаємо як є, сторінка не падає
    return f"{number:,}".replace(",", " ") + " грн"

