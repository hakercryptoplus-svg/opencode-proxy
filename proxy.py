from flask import Flask, request, Response
import requests
import os
import json
import sys

app = Flask(__name__)

# يمكن تعيين هذه المتغيرات من خلال متغيرات البيئة عند النشر
TARGET_API_BASE_URL = os.environ.get("TARGET_API_BASE_URL", "https://claude-gemma-deploy--mraboodaihakerd.replit.app/api/v1")
TARGET_API_KEY = os.environ.get("TARGET_API_KEY", "sk-cgw-ca4a05caf8847ca9190e076225f80cc7da0600959d5d52c0e561db97abe6981e")
DEFAULT_MODEL_MAPPING = os.environ.get("DEFAULT_MODEL_MAPPING", "claude-opus-4-7")

@app.route("/v1/chat/completions", methods=["POST", "GET"])
def proxy():
    print("Received request!", file=sys.stderr)
    
    if request.method == "GET":
        return "Proxy server is running.", 200

    data = request.json
    print(f"Original data: {data}", file=sys.stderr)
    
    # تحويل اسم النموذج إذا كان موجوداً في الطلب
    if 'model' in data:
        print(f"Original model: {data['model']}", file=sys.stderr)
        data['model'] = DEFAULT_MODEL_MAPPING
        print(f"Mapped model: {data['model']}", file=sys.stderr)
    
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {TARGET_API_KEY}"
    }
    
    try:
        # بناء URL الهدف بشكل صحيح (TARGET_API_BASE_URL يحتوي بالفعل على /api/v1)
        # السكربت السابق كان يضيف /chat/completions لـ URL يحتوي عليها أصلاً أو يكررها
        # سنقوم بالتأكد من بناء الرابط النهائي بشكل صحيح
        # TARGET_API_BASE_URL already contains /api/v1/chat/completions or similar
        # We should just use it directly or append only if missing
        full_target_url = TARGET_API_BASE_URL
        if not full_target_url.endswith("/chat/completions"):
            full_target_url = full_target_url.rstrip('/') + "/chat/completions"
        
        print(f"Forwarding to: {full_target_url}", file=sys.stderr)
        
        response = requests.post(full_target_url, headers=headers, json=data, stream=True)
        print(f"Forwarded. Status: {response.status_code}", file=sys.stderr)
        
        def generate():
            for chunk in response.iter_content(chunk_size=1024):
                yield chunk
        
        return Response(generate(), status=response.status_code, content_type=response.headers.get("Content-Type"))
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return json.dumps({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(port=os.environ.get("PORT", 5000), host="0.0.0.0")
