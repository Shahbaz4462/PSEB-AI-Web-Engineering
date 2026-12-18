# Muhammad Shahbaz | IUB SE 4M | PSEB AI Web Engineering
from django.urls import include, path

urlpatterns = [
    path("", include("shop.urls")),
]
