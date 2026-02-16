from django.urls import path
from .views import JobPostListCreateView, JobPostDetailView, JobPostSearchView

urlpatterns = [
    path("api/v1/jobposts/", JobPostListCreateView.as_view(), name="jobpost_list_create"),
    path("api/v1/jobposts/<int:pk>/", JobPostDetailView.as_view(), name="jobpost_detail"),
    path("api/v1/jobposts/search/", JobPostSearchView.as_view(), name="jobpost_search"),
]
