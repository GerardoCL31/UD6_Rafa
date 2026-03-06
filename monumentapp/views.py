from django.contrib.auth.models import User
from django_filters import rest_framework as filters
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import generics
from rest_framework.filters import OrderingFilter
from rest_framework.permissions import AllowAny, IsAuthenticatedOrReadOnly
from rest_framework.response import Response
from rest_framework.reverse import reverse
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .models import Monument
from .serializers import (
    CustomTokenObtainPairSerializer,
    MonumentSerializer,
    RegisterSerializer,
)


class MonumentFilter(filters.FilterSet):
    name = filters.CharFilter(field_name="name", lookup_expr="icontains")

    class Meta:
        model = Monument
        fields = ["name"]


class ApiRootView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        return Response(
            {
                "message": "Monument API",
                "endpoints": {
                    "monuments": reverse("monument-list-create", request=request),
                    "register": reverse("register", request=request),
                    "login": reverse("login", request=request),
                    "refresh": reverse("token-refresh", request=request),
                    "browse_login": reverse("rest_framework:login", request=request),
                },
                "notes": [
                    "GET de monuments es publico",
                    "POST/PUT/DELETE requieren autenticacion",
                    "Para JWT usa Authorization: Bearer <access_token>",
                ],
            }
        )


class MonumentListCreateView(generics.ListCreateAPIView):
    queryset = Monument.objects.all().order_by("id")
    serializer_class = MonumentSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = MonumentFilter
    ordering_fields = "__all__"
    ordering = ["id"]


class MonumentRetrieveUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Monument.objects.all()
    serializer_class = MonumentSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]


class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer
    permission_classes = [AllowAny]


class CustomTokenRefreshView(TokenRefreshView):
    permission_classes = [AllowAny]
