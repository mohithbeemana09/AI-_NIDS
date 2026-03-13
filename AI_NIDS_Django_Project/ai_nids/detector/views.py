import json
import random
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import DetectionLog
from .ml_predictor import predict, simulate_traffic, get_features

def dashboard(request):
    logs = DetectionLog.objects.all()[:20]
    total = DetectionLog.objects.count()
    attacks = DetectionLog.objects.exclude(prediction='Normal').count()
    normal = DetectionLog.objects.filter(prediction='Normal').count()
    high_alerts = DetectionLog.objects.filter(severity__in=['HIGH','CRITICAL']).count()
    attack_types = {}
    for log in DetectionLog.objects.exclude(prediction='Normal'):
        attack_types[log.prediction] = attack_types.get(log.prediction, 0) + 1
    context = {
        'logs': logs, 'total': total, 'attacks': attacks, 'normal': normal,
        'high_alerts': high_alerts, 'attack_types': json.dumps(attack_types),
        'features': get_features(),
    }
    return render(request, 'detector/dashboard.html', context)

def analyze_page(request):
    return render(request, 'detector/analyze.html', {'features': get_features()})

@csrf_exempt
def predict_api(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            features_vals = data.get('features', [])
            model_name = data.get('model', 'RandomForest')
            src_ip = data.get('src_ip', f"10.0.{random.randint(0,5)}.{random.randint(1,254)}")
            dst_ip = data.get('dst_ip', '192.168.1.1')
            protocol = data.get('protocol', 'TCP')
            if len(features_vals) != 41:
                return JsonResponse({'error': 'Need exactly 41 features'}, status=400)
            result = predict(features_vals, model_name)
            log = DetectionLog.objects.create(
                src_ip=src_ip, dst_ip=dst_ip, protocol=protocol,
                prediction=result['prediction'], confidence=result['confidence'],
                severity=result['severity'], model_used=model_name,
                raw_features=json.dumps(features_vals[:10])
            )
            result['log_id'] = log.id
            result['timestamp'] = log.timestamp.strftime('%Y-%m-%d %H:%M:%S')
            result['src_ip'] = src_ip
            result['dst_ip'] = dst_ip
            return JsonResponse(result)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    return JsonResponse({'error': 'POST only'}, status=405)

@csrf_exempt
def live_simulate(request):
    result = simulate_traffic()
    log = DetectionLog.objects.create(
        src_ip=result['src_ip'], dst_ip=result['dst_ip'], protocol=result['protocol'],
        prediction=result['prediction'], confidence=result['confidence'],
        severity=result['severity'], model_used='RandomForest',
    )
    result['log_id'] = log.id
    result['timestamp'] = log.timestamp.strftime('%H:%M:%S')
    return JsonResponse(result)

def get_stats(request):
    total = DetectionLog.objects.count()
    attacks = DetectionLog.objects.exclude(prediction='Normal').count()
    normal = DetectionLog.objects.filter(prediction='Normal').count()
    high = DetectionLog.objects.filter(severity__in=['HIGH','CRITICAL']).count()
    recent_alerts = []
    for log in DetectionLog.objects.exclude(prediction='Normal').order_by('-timestamp')[:5]:
        recent_alerts.append({'src_ip':log.src_ip,'dst_ip':log.dst_ip,'prediction':log.prediction,
            'severity':log.severity,'confidence':log.confidence,'time':log.timestamp.strftime('%H:%M:%S')})
    attack_dist = {}
    for log in DetectionLog.objects.exclude(prediction='Normal'):
        attack_dist[log.prediction] = attack_dist.get(log.prediction, 0) + 1
    return JsonResponse({'total':total,'attacks':attacks,'normal':normal,
        'high_alerts':high,'recent_alerts':recent_alerts,'attack_distribution':attack_dist})

def logs_page(request):
    logs = DetectionLog.objects.all()[:100]
    return render(request, 'detector/logs.html', {'logs': logs})
