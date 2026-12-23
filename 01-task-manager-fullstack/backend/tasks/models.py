from django.db import models
class Task(models.Model):
 class Status(models.TextChoices):
  TODO="todo","À faire"; DOING="doing","En cours"; DONE="done","Terminée"
 title=models.CharField(max_length=160)
 description=models.TextField(blank=True)
 status=models.CharField(max_length=10,choices=Status.choices,default=Status.TODO)
 created_at=models.DateTimeField(auto_now_add=True)
 updated_at=models.DateTimeField(auto_now=True)
 class Meta: ordering=["-created_at"]
 def __str__(self): return self.title
