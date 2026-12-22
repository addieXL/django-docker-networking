from django.shortcuts import render

# Create your views here.
from django.core.cache import cache
from django.views import View
from django.http import HttpResponse
from .models import Service
from .constants import CACHE_KEY

class Service_List(View):

    def get(self, request):
        services = cache.get(CACHE_KEY)

        if services is None:
            print("cache MISS: reading from the database")
            services = list(Service.objects.values("name", "price"))
            cache.set(CACHE_KEY, services, timeout=120)
        else:
            print("cache HIT: no database query")

        items = "".join(f"<li>{s['name']}  -  NPR {s['price']}</li>"for s in services)
        return HttpResponse(f"<html> <body> <h1> Services </h1> <ul> {items} </ul> </body> </html>")        