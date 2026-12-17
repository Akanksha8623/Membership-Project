from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .Api_view import GymMemberViewSet
from . import views

router = DefaultRouter()
router.register("api/members", GymMemberViewSet, basename="gymmember")

urlpatterns = [
    path("", views.MemberListView.as_view(), name="member_list"),
    path("add/", views.MemberCreateView.as_view(), name="member_create"),
    path("edit/<int:pk>/", views.MemberUpdateView.as_view(), name="member_update"),
    path("delete/<int:pk>/", views.MemberDeleteView.as_view(), name="member_delete"),
    path("", include(router.urls)),
]
