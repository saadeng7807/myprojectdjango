from django.db import models

# Create your models here.
class ConversaionHistory(models.Model):
     amount=models.FloatField()
     from_currancy=models.CharField(max_length=3)
     to_currancy=models.CharField(max_length=3)
     converted_amount=models.FloatField()
     date=models.DateTimeField( auto_now_add=True)

