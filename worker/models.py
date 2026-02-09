#from django.db import models

# # Create your models here.
# #class worker(models.Model):
#     worker_id =models.AutoField(primary_key=True)
#     worker_name=models.CharField(max_length=100)
#     role=models.CharField(max_length=50)
#     shift=models.CharField(max_length=20,choices=[('Day','Day'),
#                                                 ('Night','Night')])
#     class Meta:
#         db_table='tbl_worker'
#     def __str__(self):
#         return self.worker_name
from django.db import models

class worker(models.Model):
    worker_id = models.AutoField(primary_key=True)
    worker_name = models.CharField(max_length=100)
    role = models.CharField(max_length=50)
    shift =  models.CharField(max_length=20, choices=[
        ('Day', 'Day'),
        ('Night', 'Night')
    ])

    class Meta:
        db_table = 'tbl_worker'
    
    def __str__(self):
        return self.worker_name