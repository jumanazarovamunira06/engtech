from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Profile, ContactMessage


class ProfileSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source="user.username", read_only=True)
    first_name = serializers.CharField(
        source="user.first_name",
        read_only=True
    )
    last_name = serializers.CharField(
        source="user.last_name",
        read_only=True
    )
    email = serializers.EmailField(
        source="user.email",
        read_only=True
    )

    class Meta:
        model = Profile
        fields = (
            "id",
            "username",
            "first_name",
            "last_name",
            "email",
            "current_stage",
            "daily_goal_minutes",
            "streak",
            "xp",
            "native_language",
            "target_language",
            "created_at",
        )


class RegisterSerializer(serializers.ModelSerializer):

    password2 = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = (
            'username',
            'email',
            'password',
            'password2',
            'first_name',
            'last_name',
        )

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError("Passwords do not match.")
        return attrs

    def create(self, validated_data):
        validated_data.pop('password2')

        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
            first_name=validated_data['first_name'],
            last_name=validated_data['last_name'],
        )

        Profile.objects.create(user=user)

        return user


class ContactSerializer(serializers.ModelSerializer):
    name = serializers.CharField(
        max_length=100,
        error_messages={
            "blank": "Ismni kiriting.",
            "required": "Ismni kiriting.",
        },
    )
    email = serializers.EmailField(
        error_messages={
            "blank": "Emailni kiriting.",
            "required": "Emailni kiriting.",
            "invalid": "Email manzilini to'g'ri kiriting.",
        },
    )
    message = serializers.CharField(
        error_messages={
            "blank": "Xabarni kiriting.",
            "required": "Xabarni kiriting.",
        },
    )

    class Meta:
        model = ContactMessage
        fields = ("name", "email", "message")