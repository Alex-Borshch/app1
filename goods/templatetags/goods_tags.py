from django import template
from django.utils.http import urlencode

from goods.models import Category

register = template.Library()


@register.simple_tag()
def tag_categories():
    return Category.objects.all()


@register.simple_tag(
    takes_context=True
)  # будут доступны все параметры контекста из контроллера
def change_params(
    context, **kwargs
):  # kwargs - аргументы, которые мы можем передать с шаблона
    query = context["request"].GET.dict()  # создаем словарь из гет-запроса

    query.update(kwargs)  # добавляем в словарь аргументы, переданые с шаблона.
    return urlencode(query)
