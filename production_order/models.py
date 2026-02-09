from django.db import models
from part import models as part_models
from machine import models as machine_models
from worker import  models as worker_models
# Create your models here.
class production_order(models.Model):
    order_id=models.AutoField(primary_key=True)
    part=models.ForeignKey(part_models.part,on_delete=models.CASCADE)
    quantity=models.IntegerField()
    start_date=models.DateField()
    end_date=models.DateField()
    machine=models.ForeignKey(machine_models.machine,on_delete=models.CASCADE)
    worker=models.ForeignKey(worker_models.worker,on_delete=models.CASCADE)
    
    class Meta:
        db_table='tbl_production_order'

    def __str__(self): 
        return f"Order {self.order_id}"