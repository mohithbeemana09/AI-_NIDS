from django.contrib import admin
from .models import DetectionLog

@admin.register(DetectionLog)
class DetectionLogAdmin(admin.ModelAdmin):
    list_display = ['timestamp', 'src_ip', 'dst_ip', 'protocol', 'prediction', 'confidence', 'severity', 'model_used']
    list_filter = ['prediction', 'severity', 'model_used', 'protocol']
    search_fields = ['src_ip', 'dst_ip', 'prediction']
    ordering = ['-timestamp']
    readonly_fields = ['timestamp']
