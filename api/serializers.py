# ...existing code...
from rest_framework import serializers
from .models import Post, Category

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'description']

class PostSerializer(serializers.ModelSerializer):
    categories = serializers.PrimaryKeyRelatedField(queryset=Category.objects.all(), many=True, write_only=True)
    category_names = serializers.StringRelatedField(many=True, source='categories', read_only=True)
    category_details = CategorySerializer(many=True, source='categories', read_only=True)

    class Meta:
        model = Post
        fields = ['id', 'title', 'content', 'publish_date', 'categories', 'category_names', 'category_details']

    def create(self, validated_data):
        categories = validated_data.pop('categories')
        post = Post.objects.create(**validated_data)
        post.categories.set(categories)
        return post
