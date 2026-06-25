from rest_framework import serializers
from .models import Book

class BookSerializer(serializers.ModelSerializer):

    class Meta:
        model = Book
        fields = ('id', 'age', 'qala')

    def create(self, validated_data):
        user = self.context['request'].user
        return Book.objects.create(user=user, **validated_data)  