from django.db import models

# Create your models here.
class customer_list(models.Model):
    product_name = models.CharField(max_length=100),
    datetime = models.DateTimeField(),
    delivered_area = models.CharField(max_length=200),

    def __str__(self):
        return self.product_name