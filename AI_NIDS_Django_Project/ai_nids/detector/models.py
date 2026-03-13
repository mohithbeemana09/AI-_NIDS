from django.db import models

class DetectionLog(models.Model):
    SEVERITY_CHOICES = [('LOW','Low'),('MEDIUM','Medium'),('HIGH','High'),('CRITICAL','Critical')]
    timestamp = models.DateTimeField(auto_now_add=True)
    src_ip = models.CharField(max_length=50, default='Unknown')
    dst_ip = models.CharField(max_length=50, default='Unknown')
    protocol = models.CharField(max_length=20, default='TCP')
    prediction = models.CharField(max_length=50)
    confidence = models.FloatField(default=0.0)
    severity = models.CharField(max_length=10, choices=SEVERITY_CHOICES, default='LOW')
    model_used = models.CharField(max_length=50, default='RandomForest')
    raw_features = models.TextField(blank=True, null=True)
    class Meta:
        ordering = ['-timestamp']
    def __str__(self):
        return f"{self.timestamp} | {self.src_ip} -> {self.prediction}"
