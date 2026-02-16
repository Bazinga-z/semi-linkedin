from django.shortcuts import render

# Create your views here.
from django.db.models import Case, When
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView, ListAPIView
from rest_framework.permissions import IsAuthenticatedOrReadOnly, AllowAny

from semi_linkdein.permissions import IsOwnerOrReadOnly
from .models import JobPost
from .serializers import JobPostSerializer
from .documents import JobPostDocument


class JobPostListCreateView(ListCreateAPIView):
    
    serializer_class = JobPostSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    queryset = JobPost.objects.all().select_related("owner").prefetch_related("skills")

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class JobPostDetailView(RetrieveUpdateDestroyAPIView):
    
    serializer_class = JobPostSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]
    queryset = JobPost.objects.all().select_related("owner").prefetch_related("skills")


class JobPostSearchView(ListAPIView):
    
    serializer_class = JobPostSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        q = self.request.query_params.get("q")
        skill = self.request.query_params.get("skill")
        active = self.request.query_params.get("active")

        s = JobPostDocument.search()

       
        if q:
            s = s.query(
                "multi_match",
                query=q,
                fields=["title", "description", "company_name"],
            )

        
        if skill:
            s = s.filter("term", skills=skill)

        
        if active is not None:
            s = s.filter("term", is_active=(active.lower() == "true"))

        
        s = s[:200]
        hits = s.execute()

        
        ids = [int(hit.meta.id) for hit in hits.hits]
        if not ids:
            return JobPost.objects.none()

        
        ordering = Case(*[When(id=pk, then=pos) for pos, pk in enumerate(ids)])

        
        return (
            JobPost.objects.filter(id__in=ids)
            .select_related("owner")
            .prefetch_related("skills")
            .order_by(ordering)
        )

