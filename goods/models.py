from tkinter import CASCADE
from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=150, unique=True, verbose_name="Название")
    slug = models.SlugField(
        max_length=250, unique=True, blank=True, null=True, verbose_name="URL"
    )

    class Meta:
        db_table = "category"
        verbose_name = "Категория"
        verbose_name_plural = "Категории"

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=150, unique=True, verbose_name="Название")
    slug = models.SlugField(
        max_length=250, unique=True, blank=True, null=True, verbose_name="URL"
    )
    description = models.TextField(blank=True, null=True, verbose_name="Описание")
    price = models.DecimalField(
        max_digits=5, decimal_places=2, verbose_name="Цена", default=0.00
    )
    image = models.ImageField(
        verbose_name="Изображение", upload_to="goods_images", blank=True, null=True
    )
    discount = models.DecimalField(
        max_digits=5, decimal_places=2, verbose_name="Скидка в %", default=0.00
    )
    quantity = models.PositiveIntegerField(default=0, verbose_name="Количество")
    category = models.ForeignKey(
        to=Category, on_delete=models.CASCADE, verbose_name="Категория"
    )

    class Meta:
        db_table = "product"
        verbose_name = "Товар"
        verbose_name_plural = "Товары"
        ordering = ("id",)  # по какому критерию сортировать, для пагинатора

    def __str__(self):
        return f"{self.name} Количество - {self.quantity}"

    def create_id(self):
        return f"{self.id:05}"

    def calc_final_price(self):
        if self.discount:
            return round(self.price - self.price * self.discount / 100, 2)
        else:
            return self.price
