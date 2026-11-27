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
    sections = serializers.SerializerMethodField()
    topic_count = serializers.SerializerMethodField()

    class Meta:
        model = GrammarLevel
        fields = (
            "id",
            "number",
            "name",
            "description",
            "topic_count",
            "sections",
        )

    def get_topic_count(self, level):
        return level.topics.filter(is_active=True).count()

    def get_sections(self, level):
        topics = level.topics.filter(is_active=True).order_by(
            "section_number", "number"
        )

        sections = []

        for topic in topics:
            if (
                not sections
                or sections[-1]["number"] != topic.section_number
            ):
                sections.append(
                    {
                        "number": topic.section_number,
                        "title": topic.section_title,
                        "topics": [],
                    }
                )

            sections[-1]["topics"].append(
                GrammarTopicListSerializer(
                    topic, context=self.context
                ).data
            )

        return sections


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
