from django.db import models

# Create your models here.
class machine(models.Model):
    machine_id = models.AutoField(primary_key=True)
    machine_name = models.CharField(max_length=100)
    type = models.CharField(max_length=50)
    status = models.CharField(
        max_length=20,
        choices=[('Running','Running'),('Maintenance','Maintenance'),('Idle','Idle')]
    )

    class Meta:
        db_table = 'tbl_machine'

    def __str__(self):
        return self.machine_name



