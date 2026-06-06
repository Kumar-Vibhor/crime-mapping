from django.db import models

# Create your models here.
class Crimei(models.Model) :

    crime_type = models.CharField(max_length=100)
    description = models.TextField()
    latitute = models.FloatField()
    longitute = models.FloatField()
    crimecode = models.CharField()
    occuredat  = models.DateTimeField()
    arreststatus = models.BooleanField()

    def __str__(self):
        return self.crime_type




