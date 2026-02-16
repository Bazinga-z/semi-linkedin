from rest_framework import serializers
from accounts.models import Skill
from .models import JobPost


class JobPostSerializer(serializers.ModelSerializer):
    # فقط نمایش
    owner_username = serializers.CharField(
        source="owner.username",
        read_only=True
    )

    # هم read هم write
    skills = serializers.SlugRelatedField(
        many=True,
        slug_field="name",
        queryset=Skill.objects.all(),
        required=False
    )

    class Meta:
        model = JobPost
        fields = [
            "id",
            "title",
            "company_name",
            "description",
            "is_active",
            "created_at",
            "owner_username",
            "skills",
        ]
        read_only_fields = ["created_at", "owner_username"]

    def create(self, validated_data):
        skills = validated_data.pop("skills", [])
        jobpost = JobPost.objects.create(**validated_data)
        jobpost.skills.set(skills)
        return jobpost
