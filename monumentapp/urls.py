from django.urls import path
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.views import TokenRefreshView

from .views import (
    CustomTokenObtainPairView,
    MonumentListCreateView,
    MonumentRetrieveUpdateDeleteView,
    RegisterView,
)

urlpatterns = [
    path("monuments", MonumentListCreateView.as_view(), name="monument-list-create"),
    path("monuments/<int:pk>", MonumentRetrieveUpdateDeleteView.as_view(), name="monument-detail"),
    path("register", RegisterView.as_view(), name="register"),
    path("login", CustomTokenObtainPairView.as_view(permission_classes=[AllowAny]), name="login"),
    path("refresh", TokenRefreshView.as_view(permission_classes=[AllowAny]), name="token-refresh"),
]
