from django.db import models

# Create your models here.
# model => python Class
# model represents a table in the db
# attributes on the python class(model) are the fields in a table

class JobPosting(models.Model):
    #id that starts from 1 and autoincrements
    title = models.CharField(max_length=100)
    description = models.TextField()
    company = models.CharField(max_length=100)
    salary = models.IntegerField()
    is_active = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.title} | {self.company} | Active: {self.is_active}"


# python manage.py makemigrations
# creates intructions telling django how the db has changed
# python manage.py migrate
# applies the above changes to the db


#model manager -> objects
#JobPosting.objects.all()
#JobPosting.objects.get(id=1)
#JobPosting.objects.filter(title="software dev")