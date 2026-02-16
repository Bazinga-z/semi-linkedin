from django.db import models
from django.conf import settings

# Create your models here.


class JobPost(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL,
                              on_delete=models.CASCADE, related_name="job_posts")
    title = models.CharField(max_length=255)
    company_name = models.CharField(max_length=255)
    description = models.TextField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    skills = models.ManyToManyField("accounts.Skill", blank=True,
                                    related_name="job_posts")

    def __str__(self):
        return self.title
