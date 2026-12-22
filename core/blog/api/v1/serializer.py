from rest_framework import serializers
from blog.models import Post, Category
from django.urls import reverse
from accounts.models import Profile

class CategorySerializer(serializers.ModelSerializer):

    class Meta:
        model = Category
        fields = ['id', 'name']


class PostSerializer(serializers.ModelSerializer):
    snippet = serializers.ReadOnlyField(source='get_snippet')
    absolute_url = serializers.SerializerMethodField(method_name='get_abs_url')

    class Meta:
        model = Post
        fields = ['id', 'title', 'snippet', 'content', 'author', 'image', 'status', 'absolute_url', 'category', 'created_at']
        read_only_fields = ['id', 'snippet', 'author', 'absolute_url']

    def get_abs_url(self, obj):
        request = self.context['request']
        return request.build_absolute_uri(reverse('blog:api-v1:post-detail', args=(obj.pk, )))

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        pk = self.context['view'].kwargs.get('pk')
        rep['category'] = CategorySerializer(instance.category).data
        user = Profile.objects.get(id=rep['author'])
        rep['author'] = {'first_name': user.first_name, 'last_name': user.last_name, 'avatar': self.context['request'].build_absolute_uri(user.avatar.url)}
        if pk is not None:
            rep.pop('snippet', None)
            rep.pop('absolute_url', None)
        else:
            rep.pop('content')

        return rep

    def create(self, validated_data):
        validated_data['author'] = self.context['request'].user.profile
        return super().create(validated_data)   