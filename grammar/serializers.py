from rest_framework import serializers

from .models import GrammarLevel, GrammarMessage, GrammarTopic


class GrammarTopicListSerializer(serializers.ModelSerializer):
    correct_count = serializers.SerializerMethodField()

    class Meta:
        model = GrammarTopic
        fields = (
            "id",
            "number",
            "title",
            "summary",
            "pattern",
            "correct_count",
        )

    def get_correct_count(self, topic):
        counts = self.context.get("counts", {})
        return counts.get(topic.id, 0)


class GrammarLevelSerializer(serializers.ModelSerializer):
    topics = serializers.SerializerMethodField()

    class Meta:
        model = GrammarLevel
        fields = ("id", "number", "name", "description", "topics")

    def get_topics(self, level):
        topics = level.topics.filter(is_active=True).order_by("number")
        return GrammarTopicListSerializer(
            topics, many=True, context=self.context
        ).data


class GrammarTopicDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = GrammarTopic
        fields = (
            "id",
            "number",
            "title",
            "summary",
            "pattern",
            "explanation",
            "examples",
        )


class GrammarMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = GrammarMessage
        fields = ("id", "sender", "content", "is_correct", "created_at")
