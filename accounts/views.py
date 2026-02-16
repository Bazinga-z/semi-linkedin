from django.shortcuts import render

# Create your views here.

from django.db.models import Case, When
from rest_framework.generics import RetrieveUpdateAPIView, ListAPIView
from rest_framework.permissions import IsAuthenticated, AllowAny

from .models import Profile
from .serializers import ProfileSerializer
from .documents import ProfileDocument


class MyProfileView(RetrieveUpdateAPIView):
    """
    CRUD محدود: فقط پروفایل خود کاربر
    GET /api/v1/profiles/me/
    PATCH /api/v1/profiles/me/
    """
    serializer_class = ProfileSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user.profile


class ProfileListView(ListAPIView):
    """
    لیست پروفایل‌ها از DB (بدون سرچ)
    GET /api/v1/profiles/
    """
    serializer_class = ProfileSerializer
    permission_classes = [AllowAny]

    queryset = (
        Profile.objects.all()
        .select_related("user")
        .prefetch_related("skills", "experiences")
    )


class ProfileSearchView(ListAPIView):
    """
    سرچ پروفایل‌ها با Elasticsearch
    GET /api/v1/profiles/search/?q=...&skill=...&location=...
    """
    serializer_class = ProfileSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        q = self.request.query_params.get("q")
        skill = self.request.query_params.get("skill")
        location = self.request.query_params.get("location")

        s = ProfileDocument.search()

        if q:
            # سرچ روی چند فیلد
            s = s.query(
                "multi_match",
                query=q,
                fields=[
                    "headline",
                    "summary",
                    "username",
                    "first_name",
                    "last_name",
                ],
            )

        if skill:
            s = s.filter("term", skills=skill)

        if location:
            # چون location در document Text است، term مناسب نیست.
            # فعلاً ساده: match
            s = s.query("match", location=location)

        s = s[:200]
        hits = s.execute()
        ids = [int(hit.meta.id) for hit in hits.hits]

        if not ids:
            return Profile.objects.none()

        ordering = Case(*[When(id=pk, then=pos) for pos, pk in enumerate(ids)])

        return (
            Profile.objects.filter(id__in=ids)
            .select_related("user")
            .prefetch_related("skills", "experiences")
            .order_by(ordering)
        )
