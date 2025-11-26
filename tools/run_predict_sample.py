import requests, base64, json, os
url='http://127.0.0.1:5000/api/predict'
img_path=os.path.join('samples images','image1.png')
if not os.path.exists(img_path):
    print('sample not found', img_path)
    raise SystemExit(1)
with open(img_path,'rb') as f:
    files={'image': (os.path.basename(img_path), f, 'image/png')}
    data={'confidence':'0.25'}
    r = requests.post(url, files=files, data=data, timeout=120)
    print('status', r.status_code)
    try:
        j=r.json()
    except Exception as e:
        print('failed to parse json', e)
        print(r.text[:1000])
        raise
    # save annotated image
    annotated=j.get('annotated_image')
    if annotated:
        out='annotated_sample1.jpg'
        with open(out,'wb') as o:
            o.write(base64.b64decode(annotated))
        print('saved', out)
    print('inference_time_ms', j.get('inference_time_ms'))
    print('num_detections', j.get('num_detections'))
    print('detections', json.dumps(j.get('detections')[:10], indent=2))
