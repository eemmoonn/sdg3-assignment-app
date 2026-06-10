from django.db import models

class Volunteer(models.Model):
    INTEREST_CHOICES = [
        ('Mental Health', 'Mental Health & Wellness Advocacy'),
        ('Fitness & Nutrition', 'Nutrition & Active Living Support'),
        ('Disease Prevention', 'Community Medical & Disease Prevention Support'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField()
    interest = models.CharField(max_length=100, choices=INTEREST_CHOICES)
    registered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name