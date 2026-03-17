from django.db import models

class Employee(models.Model):
    emp_id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=100, null=True)
    last_name = models.CharField(max_length=100, null=True)
    dept = models.CharField(max_length=100, null=True)
    address = models.CharField(max_length=100, null=True)
    ph_no = models.IntegerField(null=True)

    class Meta:
        db_table = 'employee'

    def __str__(self):
        return self.first_name + " " + self.last_name

