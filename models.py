from django.db import models


class Resume(models.Model):

    resume_file = models.FileField(
        upload_to='resumes/'
    )

    score = models.IntegerField(
        default=0
    )

    role = models.CharField(
        max_length=100,
        default='Unknown'
    )

    uploaded_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return self.resume_file.name