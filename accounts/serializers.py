from django.dispatch import receiver
from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Profile, Skill, Experience

from rest_framework import serializers
from .models import Skill, Profile, Experience


class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = ["id", "name"]


class ExperienceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Experience
        fields = [
            "id",
            "title",
            "company",
            "start_date",
            "end_date",
            "description",
        ]


class ProfileSerializer(serializers.ModelSerializer):
    # فقط نمایش
    skills = SkillSerializer(many=True, read_only=True)
    experiences = ExperienceSerializer(many=True, read_only=True)

    # فقط برای نوشتن (update)
    skill_ids = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Skill.objects.all(),
        write_only=True,
        required=False
    )

    class Meta:
        model = Profile
        fields = [
            "id",
            "headline",
            "summary",
            "location",
            "skills",
            "skill_ids",
            "experiences",
        ]

    def update(self, instance, validated_data):
        skill_ids = validated_data.pop("skill_ids", None)
        instance = super().update(instance, validated_data)

        if skill_ids is not None:
            instance.skills.set(skill_ids)

        return instance


