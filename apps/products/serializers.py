from django.utils.text import slugify
from rest_framework import serializers

from apps.products.models import Product


class ProductModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        exclude = ['slug', 'created_at', 'updated_at', 'is_active', 'is_featured']


    def create(self, validated_data):
        slug = slugify(validated_data.get('name'))
        product = Product.objects.filter(slug=slug)
        while product.exists():
            slug = f"{slug} - {Product.generate.id()}"
            product = Product.objects.filter(slug=slug)

        validated_data['slug'] = slug
        return Product.objects.create(**validated_data)