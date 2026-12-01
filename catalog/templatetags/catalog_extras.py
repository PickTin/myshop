from django import template

register = template.Library()


@register.filter
def ukr_plural(count, forms):
    one, few, many = forms.split(',')
    n = abs(int(count))

    if n % 10 == 1 and n % 100 != 11:
        word = one

    elif 2 <= n % 10 <= 4 and not (12 <= n % 100 <= 14):
        word = few
    else:
        word = many

    return f"{count} {word}"