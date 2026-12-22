from django.db import models

class Service(models.Model):
    name = models.CharField(max_length=100)
    price = models.PositiveBigIntegerField()

    def __str__(self):
        return self.name


        # docker compose exec web python manage.py shell -c 
        # "from products.models import Service; Service.objects.create(name='Consultation', price=1500); Service.objects.create(name='Installation', price=2500); Service.objects.create(name='Maintenance', price=1000); "
        # "Service.objects.create(name='Repair', price=3000); 
        # Service.objects.create(name='Support', price=500)"