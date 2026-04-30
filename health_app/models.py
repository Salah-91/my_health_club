from django.db import models

class HealthRecord(models.Model):
    weight = models.FloatField()
    height = models.FloatField()
    age = models.IntegerField()
    gender = models.CharField(max_length=10)
    activity = models.CharField(max_length=20)
    bmi = models.FloatField()
    bmi_category = models.CharField(max_length=30)
    calories = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"BMI: {self.bmi} - {self.bmi_category}"
