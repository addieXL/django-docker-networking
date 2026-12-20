from django.urls import path
from profiles import views

urlpatterns = [
    path("", views.Users.as_view(), name="display_users_page"),
]