from django.db import models

class Flowers(models.Model):
    name = models.CharField(max_length=80, null=True)
    price = models.DecimalField(max_digits=6, decimal_places=2) 
    is_best_seller = models.BooleanField(default=False)

    def __str__(self):
       return(f'{self.name}{self.is_best_seller}')

    class Meta:
        db_table='flower'

class Gift(models.Model):
    name = models.CharField(max_length=80)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    in_stock = models.BooleanField(default=True)
    # ForeignKey(): 1 to many relationship (one flower can be paired with many gifts)
    flower = models.ForeignKey(Flowers, on_delete=models.CASCADE, related_name='gifts')

    def __str__(self):
        return f'{self.name}'

    class Meta:
        db_table = 'gifts'