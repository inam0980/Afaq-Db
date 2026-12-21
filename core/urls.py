from django.urls import path

from core import lists, views

app_name = "core"

urlpatterns = [
    path("health/", views.health, name="health"),
    path("lists/", lists.lists, name="lists"),
    path("lists/<slug:kind>/new/", lists.list_add, name="list_add"),
    path("lists/<slug:kind>/<int:pk>/", lists.list_edit, name="list_edit"),
]
