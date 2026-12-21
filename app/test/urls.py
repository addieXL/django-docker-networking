from django.urls import path
from . import views

# def home(request):
#     return HttpResponse("Products page works!")

urlpatterns = [
    path('test',views.Caching_test.as_view())
]