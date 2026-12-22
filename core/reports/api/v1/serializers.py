from rest_framework import serializers
from reports.models import Report, Category, Vote, ReportUpdate
from django.urls import reverse
from accounts.models import Profile

class CategorySerializer(serializers.ModelSerializer):

    class Meta:
        model = Category
        fields = ['id', 'name', 'description']

class ReportSerializer(serializers.ModelSerializer):
    absolute_url = serializers.SerializerMethodField(method_name='get_abs_url')

    class Meta:
        model = Report
        fields = ['id', 'title', 'description', 'category', 'created_by', 'absolute_url', 'latitude', 'longitude', 'image', 'status', 'created_at']
        read_only_fields = ['id', 'created_by', 'absolute_url', 'created_at', 'status']

    def get_abs_url(self, obj):
        request = self.context['request']
        return request.build_absolute_uri(reverse('reports:api-v1:report-detail', args=(obj.pk, )))

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        rep['category'] = CategorySerializer(instance.category).data
        user = Profile.objects.get(id=rep['created_by']) 
        rep['created_by'] = {'first_name': user.first_name, 'last_name': user.last_name, 'avatar': self.context['request'].build_absolute_uri(user.avatar.url)}
        if self.context['view'].kwargs.get('pk'):
            rep.pop('absolute_url')
        return rep

    def create(self, validated_data):
        validated_data['created_by'] = self.context['request'].user.profile
        return super().create(validated_data)

class VoteSerializer(serializers.ModelSerializer):

    class Meta:
        model = Vote
        fields = ['id', 'created_by', 'report', 'created_date']
        read_only_fields = ['id', 'created_by', 'created_date']

    def validate(self, attrs):
        vote_obj = Vote.objects.filter(created_by=self.context['request'].user.profile, report=attrs['report'])
        if vote_obj:
            raise serializers.ValidationError({'detail': 'you already voted for this report and cant vote again!'})
        return super().validate(attrs)

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        user = Profile.objects.get(id=rep['created_by']) 
        rep['created_by'] = {'first_name': user.first_name, 'last_name': user.last_name, 'avatar': self.context['request'].build_absolute_uri(user.avatar.url)}
        return rep

    def create(self, validated_data):
        validated_data['created_by'] = self.context['request'].user.profile
        return super().create(validated_data)

class ReportStatusSerializer(serializers.ModelSerializer):
    update_description = serializers.CharField(required=False, allow_blank=True)

    class Meta:
        model = Report
        fields = ['status', 'update_description']

class ReportUpdateSerializer(serializers.ModelSerializer):

    class Meta:
        model = ReportUpdate
        fields = ['report', 'old_status', 'new_status', 'description', 'created_by', 'created_date']