import requests
import time

def audit_speed(url):
    start = time.time()
    try:
        r = requests.get(url)
        load_time = time.time() - start
        status = r.status_code
    except Exception as e:
        load_time = None
        status = None
    return {
        'status_code': status,
        'load_time': load_time
    }
