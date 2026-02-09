from django.db import models

# Create your models here.


class part(models.Model):
    part_id = models.AutoField(primary_key=True)
    part_name = models.CharField(max_length=100)
    material = models.CharField(max_length=50)
    unit_cost = models.DecimalField(max_digits=10, decimal_places=2)
    stock_qty = models.IntegerField()

    class Meta:
        db_table = 'tbl_part'

    def __str__(self):
        return f"{self.part_name} ({self.material})"
