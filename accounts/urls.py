from django.urls import path
from .views import MyProfileView, ProfileListView, ProfileSearchView

urlpatterns = [
    path("api/v1/profiles/me/", MyProfileView.as_view(), name="my_profile"),
    path("api/v1/profiles/", ProfileListView.as_view(), name="profiles_list"),
    path("api/v1/profiles/search/", ProfileSearchView.as_view(), name="profiles_search"),
]
