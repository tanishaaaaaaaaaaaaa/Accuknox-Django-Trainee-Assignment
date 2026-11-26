from django.contrib import admin
from django.urls import path
from signals_demo import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("q1/", views.q1_sync_or_async),
    path("q2/", views.q2_same_thread),
    path("q3/", views.q3_same_transaction),
    path("rectangle/", views.rectangle_demo),
]