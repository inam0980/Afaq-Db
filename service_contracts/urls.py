from django.urls import path

from service_contracts import views

app_name = "service_contracts"

urlpatterns = [
    path("", views.contract_list, name="list"),
    path("new/", views.contract_create, name="create"),
    path("visits/", views.visit_list, name="visits"),
    path("<int:pk>/", views.contract_detail, name="detail"),
    path("<int:pk>/edit/", views.contract_update, name="update"),
    path("<int:pk>/extend/", views.contract_extend, name="extend"),
    path("<int:pk>/renew/", views.contract_renew, name="renew"),
    path("<int:pk>/cancel/", views.contract_cancel, name="cancel"),
    path("visits/<int:pk>/job/", views.visit_job, name="visit_job"),
    path("visits/<int:pk>/complete/", views.visit_complete, name="visit_complete"),
    path("visits/<int:pk>/reopen/", views.visit_reopen, name="visit_reopen"),
    path("payments/<int:pk>/invoice/", views.payment_invoice, name="payment_invoice"),
]
