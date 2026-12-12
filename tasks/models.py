from django.db import models
import uuid
# Create your models here.
class Task(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=200)
    description = models.TextField()
    completed = models.BooleanField(default=False)
    priority = models.CharField(
        max_length=10,
        choices=[
            ('low','Low'),
            ('medium','Medium'),
            ('high','High')

        ],
        default='medium'
    )
    due_date = models.DateField(null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title