from django.core.paginator import Paginator
from django.shortcuts import get_list_or_404, render
from goods.models import Product
from goods.utils import q_search


def catalog(request, category_slug=None):

    page_number = request.GET.get(
        "page", 1
    )  # второй параметр страница по умолчанию, если нет page_number

    on_sale = request.GET.get("on_sale", None)  # Параметры гет запроса (скидка)
    order_by = request.GET.get("order_by", None)  # Сортировка
    query = request.GET.get("q", None)  # Поиск

    # Добавление фильтров по очереди по мере необходимости

    if category_slug == "all":
        products = Product.objects.all()

    elif query:
        products = q_search(query)

    else:
        products = get_list_or_404(Product.objects.filter(category__slug=category_slug))

    if on_sale:
        products = products.filter(discount__gt=0)

    if order_by and order_by != "default":
        products = products.order_by(order_by)

    paginator = Paginator(products, 3)  # количество товаров на странице
    current_page = paginator.page((page_number))  # с какой страницы начинать показ

    context = {"products": current_page, "slug_url": category_slug}
    return render(request, "goods/catalog.html", context)


def product(request, product_slug):
    product = Product.objects.get(slug=product_slug)
    context = {"product": product}
    return render(request, "goods/product.html", context)
