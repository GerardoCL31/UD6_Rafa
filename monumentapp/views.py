from django.contrib.auth.models import User
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import generics
from rest_framework.filters import OrderingFilter
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.views import TokenObtainPairView

from .models import Monument
from .serializers import (
    CustomTokenObtainPairSerializer,
    MonumentSerializer,
    RegisterSerializer,
)


class MonumentListCreateView(generics.ListCreateAPIView):
    queryset = Monument.objects.all()
    serializer_class = MonumentSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ["name"]
    ordering_fields = "__all__"
    ordering = ["id"]


class MonumentRetrieveUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Monument.objects.all()
    serializer_class = MonumentSerializer


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]


class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer
    permission_classes = [AllowAny]
