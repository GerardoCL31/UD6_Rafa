from django.urls import re_path

from .views import (
    ApiRootView,
    CustomTokenObtainPairView,
    CustomTokenRefreshView,
    MonumentListCreateView,
    MonumentRetrieveUpdateDeleteView,
    RegisterView,
)

urlpatterns = [
    re_path(r"^$", ApiRootView.as_view(), name="api-root"),
    re_path(r"^monuments/?$", MonumentListCreateView.as_view(), name="monument-list-create"),
    re_path(r"^monuments/(?P<pk>\d+)/?$", MonumentRetrieveUpdateDeleteView.as_view(), name="monument-detail"),
    re_path(r"^register/?$", RegisterView.as_view(), name="register"),
    re_path(r"^login/?$", CustomTokenObtainPairView.as_view(), name="login"),
    re_path(r"^refresh/?$", CustomTokenRefreshView.as_view(), name="token-refresh"),
]
