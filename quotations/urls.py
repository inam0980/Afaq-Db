from django.urls import path

from quotations import views

app_name = "quotations"

urlpatterns = [
    path("", views.quotation_list, name="list"),
    path("new/", views.quotation_create, name="create"),
    path("<int:pk>/", views.quotation_detail, name="detail"),
    path("<int:pk>/edit/", views.quotation_update, name="update"),
    *[path(f"<int:pk>/{action}/", views.quotation_action, {"action": action}, name=action)
      for action in ("send", "accept", "reject", "revise")],
    path("<int:pk>/job/", views.quotation_job, name="job"),
    path("<int:pk>/contract/", views.quotation_contract, name="contract"),
    path("<int:pk>/invoice/", views.quotation_invoice, name="invoice"),
]
