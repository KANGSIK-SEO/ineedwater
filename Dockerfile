# 베이스 이미지: Python 3.11 slim
FROM python:3.11-slim

# 메타데이터
LABEL maintainer="kangsikseoul@icloud.com"
LABEL description="Codyssey Week 1 - AI/SW Development Workstation"
LABEL org.opencontainers.image.title="codyssey-week1-web"

# 환경 변수
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    APP_ENV=production \
    PORT=5000

# 작업 디렉토리 설정
WORKDIR /app

# 의존성 파일 복사
COPY requirements.txt .

# 필수 패키지 설치 및 Python 의존성 설치
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/* && \
    pip install --no-cache-dir -r requirements.txt

# 애플리케이션 코드 복사
COPY app/ .

# 권한 설정: 애플리케이션 파일 (644), 디렉토리 (755)
RUN chmod 755 /app && \
    chmod 644 /app/server.py

# 헬스체크
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:${PORT}/health || exit 1

# 포트 노출
EXPOSE ${PORT}

# 실행 명령
CMD ["python", "server.py"]
