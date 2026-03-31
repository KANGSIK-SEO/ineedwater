#!/usr/bin/env python3
"""
Codyssey Week 1 - AI/SW 개발 워크스테이션 구축
간단한 웹 서버 (Flask 기반)
"""
from flask import Flask
from datetime import datetime
import os

app = Flask(__name__)
PORT = int(os.getenv('PORT', 5000))
ENV = os.getenv('APP_ENV', 'production')

@app.route('/')
def index():
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>Codyssey Week 1 - Web Server</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 50px; background: #f0f0f0; }}
            .container {{ background: white; padding: 30px; border-radius: 10px; }}
            h1 {{ color: #333; }}
            .info {{ background: #e8f4f8; padding: 15px; border-radius: 5px; margin: 15px 0; }}
            code {{ background: #f5f5f5; padding: 2px 6px; border-radius: 3px; }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🚀 Codyssey Week 1</h1>
            <h2>AI/SW 개발 워크스테이션 구축</h2>

            <div class="info">
                <p><strong>서버 정보:</strong></p>
                <p>Environment: <code>{ENV}</code></p>
                <p>Port: <code>{PORT}</code></p>
                <p>Started at: <code>{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</code></p>
            </div>

            <div class="info">
                <p><strong>✓ 점검 항목:</strong></p>
                <ul>
                    <li>✓ Python 웹 서버 실행 성공</li>
                    <li>✓ Flask 프레임워크 정상 작동</li>
                    <li>✓ 포트 매핑 정상 작동</li>
                    <li>✓ Docker 컨테이너 격리 환경 확인</li>
                </ul>
            </div>
        </div>
    </body>
    </html>
    """

@app.route('/health')
def health():
    return {'status': 'healthy', 'timestamp': datetime.now().isoformat()}

if __name__ == '__main__':
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 서버 시작 - PORT: {PORT}, ENV: {ENV}")
    app.run(host='0.0.0.0', port=PORT, debug=True)
