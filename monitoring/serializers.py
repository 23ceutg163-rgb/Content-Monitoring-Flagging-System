from rest_framework import serializers

from .models import ContentItem, Flag, Keyword


class KeywordSerializer(serializers.ModelSerializer):
    class Meta:
        model = Keyword
        fields = ['id', 'name', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class ContentItemSummarySerializer(serializers.ModelSerializer):
    class Meta:
        model = ContentItem
        fields = ['id', 'title', 'source', 'body', 'external_id', 'last_updated']
        read_only_fields = fields


class FlagSerializer(serializers.ModelSerializer):
    keyword_name = serializers.CharField(source='keyword.name', read_only=True)
    content_item = ContentItemSummarySerializer(read_only=True)

    class Meta:
        model = Flag
        fields = [
            'id',
            'keyword',
            'keyword_name',
            'content_item',
            'score',
            'status',
            'reviewed_by',
            'reviewed_at',
            'created_at',
            'updated_at',
        ]
        read_only_fields = [
            'id',
            'keyword',
            'keyword_name',
            'content_item',
            'score',
            'created_at',
            'updated_at',
            'reviewed_at',
        ]


class FlagStatusUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Flag
        fields = ['status', 'reviewed_by']
