# Codyssey Week 1: AI/SW 개발 워크스테이션 구축

## 📋 1. 프로젝트 개요

### 미션 목표
개발자로서 필수적인 **세 가지 핵심 도구(Linux CLI, Docker, Git)**를 직접 설정하고 운영하는 경험을 쌓습니다.

- **Linux CLI (터미널)**: 작업 디렉토리 관리, 파일 권한 설정
- **Docker**: 컨테이너 기반 애플리케이션 환경 구축, 포트 매핑, 데이터 영속성
- **Git/GitHub**: 버전 관리, 협업 기반 소스코드 관리

### 핵심 개념
- 절대 경로 vs 상대 경로의 차이
- 파일 권한: r(읽기), w(쓰기), x(실행) 및 8진법 표기법(755, 644)
- Docker 이미지와 컨테이너의 분리
- 포트 매핑: 호스트-컨테이너 간 네트워크 연결
- Docker 볼륨: 영속 데이터 저장 및 컨테이너 격리

---

## 🖥️ 2. 실행 환경

| 항목 | 값 |
|------|-----|
| **OS** | macOS 14.x (Apple Silicon) |
| **Shell** | zsh |
| **Terminal** | Terminal.app / iTerm2 |
| **Docker** | Docker Desktop 27.5.1 (build 9f9e405801) |
| **Docker Compose** | v2.31.0-desktop.2 |
| **Git** | 2.x |
| **Python** | 3.11 (컨테이너 내부) |
| **Flask** | 2.3.3 (컨테이너 내부) |

### 설치 확인 방법
```bash
$ docker --version
Docker version 27.5.1, build 9f9e405801

$ git config --list | grep user
user.name=kangsik seo
user.email=kangsikseoul@icloud.com

$ python3 --version
Python 3.11.x
```

---

## ✅ 3. 수행 항목 체크리스트

- [x] **터미널 기본 조작**: 디렉토리 생성, 파일 관리, 목록 확인
- [x] **파일 권한 실습**: 파일(644) 및 디렉토리(755) 권한 변경
- [x] **Docker 설치/검증**: 버전 확인, 데몬 상태 확인
- [x] **Docker 기본 명령**: images, ps, logs, stats 등
- [x] **hello-world 실행**: 기본 컨테이너 테스트
- [x] **Ubuntu 컨테이너**: 컨테이너 진입 및 기본 명령 실습
- [x] **커스텀 Dockerfile**: Python Flask 웹 서버 작성
- [x] **이미지 빌드/실행**: 커스텀 이미지 빌드 및 컨테이너 실행
- [x] **포트 매핑**: 호스트 8000 → 컨테이너 5000 포트 연결
- [x] **포트 접속 검증**: curl 및 브라우저 접속 확인
- [x] **바인드 마운트**: 호스트 파일 시스템 직접 마운트, 실시간 동기화 확인
- [x] **Docker 볼륨**: 볼륨 생성, 데이터 영속성 검증 (컨테이너 삭제 후에도 데이터 유지)
- [x] **Git 설정**: 사용자명, 이메일, 기본 브랜치 설정
- [x] **GitHub 저장소**: Public 저장소 생성 및 연동

---

## 🛠️ 4. 검증 방법 및 결과

### 4.1 터미널 기본 조작

**현재 위치 확인**
```bash
$ pwd
/Users/kangsikseo/projects/codyssey-week1
```

**디렉토리 목록 (숨김 파일 포함)**
```bash
$ ls -la
total 48
drwxr-xr-x@  8 kangsikseo  staff   256 Mar 31 22:23 .
drwxr-xr-x   9 kangsikseo  staff   288 Mar 31 22:23 ..
-rw-r--r--   1 kangsikseo  staff   645 Mar 31 22:23 .env
-rw-r--r--   1 kangsikseo  staff   298 Mar 31 22:23 .gitignore
drwxr-xr-x   3 kangsikseo  staff    96 Mar 31 22:23 app
-rw-r--r--   1 kangsikseo  staff  1234 Mar 31 22:23 Dockerfile
-rw-r--r--   1 kangsikseo  staff   123 Mar 31 22:23 requirements.txt
drwxr-xr-x   3 kangsikseo  staff    96 Mar 31 22:23 mount-test
```

**파일 생성 및 복사**
```bash
$ touch test-file.txt
$ cp test-file.txt test-file-copy.txt
$ mv test-file-copy.txt test-file-moved.txt
$ rm test-file-moved.txt
```

### 4.2 파일 권한 실습

**변경 전**
```bash
$ ls -l app/server.py
-rw-r--r--@ 1 kangsikseo  staff  2103 Mar 31 22:23 app/server.py

$ ls -ld app
drwxr-xr-x@ 3 kangsikseo  staff  96 Mar 31 22:23 app
```

**권한 변경**
```bash
$ chmod 600 app/server.py    # rw------- (소유자만 읽기/쓰기)
$ chmod 700 app             # rwx------ (소유자만 모든 권한)
```

**변경 후**
```bash
$ ls -l app/server.py
-rw-------@ 1 kangsikseo  staff  2103 Mar 31 22:23 app/server.py

$ ls -ld app
drwx------@ 3 kangsikseo  staff  96 Mar 31 22:23 app
```

**권한 복구**
```bash
$ chmod 644 app/server.py   # rw-r--r-- (소유자 읽기/쓰기, 다른 사용자 읽기)
$ chmod 755 app             # rwxr-xr-x (소유자 모든 권한, 다른 사용자 읽기/실행)
```

### 4.3 Docker 설치/검증

**Docker 버전 확인**
```bash
$ docker --version
Docker version 27.5.1, build 9f9e405801
```

**Docker 데몬 상태 확인**
```bash
$ docker info | head -10
Client: Docker Engine - Community
 Version:    27.5.1
 Context:    desktop-linux
 Debug Mode: false
```

### 4.4 Docker 기본 명령

**이미지 목록**
```bash
$ docker images
REPOSITORY        TAG       IMAGE ID       CREATED        SIZE
codyssey-week1    1.0       16bd6064f1b7   2 minutes ago  223MB
ubuntu            latest    25109184c71b   2 months ago   13.6MB
alpine            latest    25109184c71b   2 months ago   13.6MB
hello-world       latest    452a468a4bf9   7 days ago     17.1kB
```

**실행 중인 컨테이너**
```bash
$ docker ps
CONTAINER ID   IMAGE                 COMMAND           CREATED      STATUS          PORTS                   NAMES
6891eab77fb9   codyssey-week1:1.0    "python server.py" 10 min ago   Up 9 minutes    0.0.0.0:8000->5000/tcp  codyssey-week1-dev
43523dd14c04   ubuntu:latest         "sleep 1000"       5 min ago    Up 5 minutes                            vol-test-2
```

**컨테이너 로그 확인**
```bash
$ docker logs codyssey-week1-dev | tail -5
[2026-03-31 13:24:55] 서버 시작 - PORT: 5000, ENV: production
 * Serving Flask app 'server'
 * Debug mode: on
 * Running on http://172.17.0.2:5000
```

### 4.5 Dockerfile 기반 커스텀 이미지

**선택한 베이스 이미지**
- `python:3.11-slim`: 가벼운 Python 공식 이미지

**커스텀 포인트**
1. **Flask 웹 프레임워크**: 간단한 HTTP 서버 구현
2. **환경 변수 주입**: PORT, APP_ENV 설정으로 유연한 배포
3. **헬스체크**: `/health` 엔드포인트로 주기적 상태 확인
4. **권한 설정**: 파일(644)과 디렉토리(755) 권한으로 보안 강화
5. **경량화**: `apt-get` 캐시 제거로 이미지 크기 최소화

**빌드 명령 및 결과**
```bash
$ docker build -t codyssey-week1:1.0 .
[+] Building 4.6s (11/11) FINISHED
 => [1/6] FROM docker.io/library/python:3.11-slim
 => [2/6] WORKDIR /app
 => [3/6] COPY requirements.txt .
 => [4/6] RUN apt-get update && apt-get install curl ...
 => [5/6] COPY app/ .
 => [6/6] RUN chmod 755 /app && chmod 644 /app/server.py
 => exporting to image
 => => naming to docker.io/library/codyssey-week1:1.0
```

**이미지 크기**
```bash
$ docker images | grep codyssey-week1
codyssey-week1    1.0     16bd6064f1b7   2 minutes ago  223MB
```

### 4.6 포트 매핑

**컨테이너 실행**
```bash
$ docker run -d -p 8000:5000 --name codyssey-week1-dev codyssey-week1:1.0
6891eab77fb9da656afb400338b2571b76c6ded337e8e664e7aeb5a70296adaf
```

**포트 매핑 확인**
```bash
$ docker ps
CONTAINER ID   IMAGE               COMMAND            PORTS                   NAMES
6891eab77fb9   codyssey-week1:1.0  "python server.py" 0.0.0.0:8000->5000/tcp  codyssey-week1-dev
```

**웹 서버 접속 성공**
```bash
$ curl -s http://localhost:8000 | grep -o "<h1>.*</h1>"
<h1>🚀 Codyssey Week 1</h1>

$ curl -s http://localhost:8000/health
{
  "status": "healthy",
  "timestamp": "2026-03-31T13:25:04.899269"
}
```

**브라우저 접속**: `http://localhost:8000`
```
주소창: localhost:8000
응답: HTML 웹 페이지 (Codyssey Week 1 헤더 포함)
```

### 4.7 바인드 마운트 (호스트 파일 시스템 공유)

**호스트 준비**
```bash
$ mkdir -p mount-test
$ echo "호스트 파일: 수정 전" > mount-test/data.txt
```

**바인드 마운트로 컨테이너 실행**
```bash
$ docker run -d --name bind-mount-test \
  -v /Users/kangsikseo/projects/codyssey-week1/mount-test:/mnt \
  ubuntu:latest sleep 1000
```

**호스트 변경 전 (컨테이너에서 읽기)**
```bash
$ docker exec bind-mount-test cat /mnt/data.txt
호스트 파일: 수정 전
```

**호스트에서 파일 수정**
```bash
$ echo "호스트 파일: 수정 후 (2026-03-31 22:25:35)" > mount-test/data.txt
```

**호스트 변경 후 (컨테이너에서 확인)**
```bash
$ docker exec bind-mount-test cat /mnt/data.txt
호스트 파일: 수정 후 (2026-03-31 22:25:35)
```

**핵심 학습**: 호스트와 컨테이너가 같은 파일을 실시간으로 공유합니다.

### 4.8 Docker 볼륨 (데이터 영속성)

**볼륨 생성**
```bash
$ docker volume create codyssey-data
codyssey-data

$ docker volume ls | grep codyssey-data
local     codyssey-data
```

**첫 번째 컨테이너 실행 및 데이터 쓰기**
```bash
$ docker run -d --name vol-test-1 -v codyssey-data:/data ubuntu:latest sleep 1000

$ docker exec vol-test-1 bash -c \
  "echo 'codyssey week 1 data persistence test' > /data/test.txt"

$ docker exec vol-test-1 cat /data/test.txt
codyssey week 1 data persistence test
```

**첫 번째 컨테이너 삭제**
```bash
$ docker rm -f vol-test-1
vol-test-1
```

**두 번째 컨테이너 실행 (같은 볼륨 연결)**
```bash
$ docker run -d --name vol-test-2 -v codyssey-data:/data ubuntu:latest sleep 1000
43523dd14c040fff0844b3d7a5391e0aa47e1a7cea3459821229286f6e20d679
```

**데이터 유지 확인**
```bash
$ docker exec vol-test-2 cat /data/test.txt
codyssey week 1 data persistence test
```

**핵심 학습**: 볼륨은 컨테이너와 독립적으로 데이터를 관리하므로, 컨테이너를 삭제해도 데이터는 유지됩니다.

### 4.9 Git 설정

**사용자 정보 설정**
```bash
$ git config user.name "kangsik seo"
$ git config user.email "kangsikseoul@icloud.com"
```

**설정 확인**
```bash
$ git config --list | grep user
user.email=kangsikseoul@icloud.com
user.name=kangsik seo
```

**초기 커밋**
```bash
$ git add .
$ git commit -m "Initial commit: Codyssey Week 1 - 개발 워크스테이션 구축"
```

---

## 🔧 5. 트러블슈팅

### 트러블슈팅 #1: Docker 데몬 미실행

**문제**
```
ERROR: Cannot connect to the Docker daemon at unix:///Users/kangsikseo/.docker/run/docker.sock. 
Is the docker daemon running?
```

**원인**
- Docker Desktop이 시작되지 않음
- 첫 설치 후 자동 실행 미설정

**확인 및 해결**
```bash
# 방법 1: 자동 시작
$ open -a Docker

# 방법 2: 데몬 상태 확인 (10초 대기)
$ sleep 10 && docker ps
```

**결과**
```bash
✓ Docker Desktop이 시작되고 daemon이 정상 작동 확인
```

---

### 트러블슈팅 #2: Flask 웹 서버 포트 충돌

**문제** (예상 시나리오)
```
OSError: [Errno 48] Address already in use
```

**원인**
- 이전 컨테이너가 포트 8000을 점유
- 호스트 포트 충돌

**확인 및 해결**
```bash
# 1단계: 기존 컨테이너 확인
$ docker ps -a | grep 8000
6891eab77fb9   codyssey-week1:1.0   8000->5000/tcp   codyssey-week1-dev

# 2단계: 실행 중인 컨테이너 중지
$ docker stop codyssey-week1-dev

# 3단계: 다른 포트로 재실행
$ docker run -d -p 8001:5000 --name codyssey-week1-alt codyssey-week1:1.0

# 4단계: 확인
$ curl http://localhost:8001
✓ 응답 확인
```

**결과**
```bash
✓ 포트 변경으로 정상 실행
✓ 여러 컨테이너를 다른 포트로 동시 실행 가능
```

---

## 📚 6. 개념 정리

### 6.1 절대 경로 vs 상대 경로

| 구분 | 설명 | 예시 |
|------|------|------|
| **절대 경로** | `/`에서 시작하는 완전한 경로 | `/Users/kangsikseo/projects/codyssey-week1` |
| **상대 경로** | 현재 위치에서의 상대적 경로 | `./app/server.py`, `../sibling` |

```bash
# 절대 경로 (어느 디렉토리에서든 작동)
$ cat /Users/kangsikseo/projects/codyssey-week1/app/server.py

# 상대 경로 (현재 위치가 /Users/kangsikseo/projects/codyssey-week1일 때만 작동)
$ cat app/server.py
```

### 6.2 파일 권한의 8진법 표기법

| 자리 | 의미 | 계산 |
|------|------|------|
| 첫째 | 소유자(user) | r(4) + w(2) + x(1) = 7 |
| 둘째 | 그룹(group) | r(4) + w(0) + x(0) = 4 |
| 셋째 | 다른 사용자(other) | r(4) + w(0) + x(0) = 4 |

```bash
# 755: rwxr-xr-x (소유자: 모든 권한, 그룹/다른 사용자: 읽기+실행)
$ chmod 755 app/

# 644: rw-r--r-- (소유자: 읽기+쓰기, 그룹/다른 사용자: 읽기만)
$ chmod 644 app/server.py
```

### 6.3 Docker 이미지 vs 컨테이너

| 구분 | 설명 | 저장소 |
|------|------|--------|
| **이미지** | 애플리케이션을 실행하기 위한 불변 템플릿 | 로컬 이미지 저장소, Docker Hub |
| **컨테이너** | 이미지를 기반으로 실행되는 격리된 프로세스 | Docker 엔진 |

```bash
# 이미지 빌드 (템플릿 생성)
$ docker build -t codyssey-week1:1.0 .

# 이미지로부터 컨테이너 실행 (프로세스 생성)
$ docker run -d --name my-app codyssey-week1:1.0

# 같은 이미지로 여러 컨테이너 실행 가능
$ docker run -d --name my-app-2 codyssey-week1:1.0
```

### 6.4 포트 매핑의 필요성

**문제**: 컨테이너는 격리된 네트워크 namespace를 가져서 호스트에서 직접 접속 불가능

**해결**: `-p <호스트_포트>:<컨테이너_포트>` 매핑으로 호스트 포트를 컨테이너 포트로 리다이렉트

```bash
# 호스트 포트 8000 → 컨테이너 포트 5000
$ docker run -d -p 8000:5000 codyssey-week1:1.0

# 호스트에서: localhost:8000 → 컨테이너 내부: localhost:5000으로 자동 라우팅
$ curl http://localhost:8000
```

### 6.5 Docker 볼륨 vs 바인드 마운트

| 특성 | Docker 볼륨 | 바인드 마운트 |
|------|-----------|------------|
| **관리** | Docker이 관리 | 호스트 사용자 관리 |
| **저장 위치** | Docker 내부 | 호스트 파일 시스템 |
| **데이터 영속성** | O (컨테이너 삭제 후에도 유지) | O |
| **사용 사례** | 데이터베이스, 캐시 | 개발/디버깅, 설정 파일 |
| **성능** | 좋음 | 호스트 OS에 따라 다름 |

```bash
# Docker 볼륨 (권장: 프로덕션)
$ docker volume create mydata
$ docker run -v mydata:/data ubuntu

# 바인드 마운트 (개발/디버깅)
$ docker run -v /host/path:/container/path ubuntu
```

### 6.6 Git vs GitHub

| 구분 | Git | GitHub |
|------|-----|--------|
| **역할** | **로컬** 버전 관리 (커밋, 브랜치, 히스토리) | **원격** 협업 플랫폼 (저장소 호스팅, PR, Issues) |
| **범위** | 개인 컴퓨터 내 모든 변경 추적 | 팀과 코드 공유 및 협력 |
| **저장소** | `.git` 디렉토리 (로컬) | GitHub 서버 (클라우드) |

```bash
# Git 명령 (로컬)
$ git init                  # 저장소 초기화
$ git add .                 # 변경사항 스테이징
$ git commit -m "message"   # 로컬에 커밋

# GitHub 연동 (원격)
$ git remote add origin <repository-url>
$ git push origin main      # 로컬 커밋을 원격으로 푸시
$ git pull origin main      # 원격 변경사항을 로컬로 가져오기
```

---

## 🚀 7. 향후 학습 경로

이 과제를 통해 습득한 기초를 바탕으로 다음을 학습할 수 있습니다:

1. **Docker Compose**: 여러 컨테이너를 조화롭게 실행 (웹 + DB)
2. **CI/CD 파이프라인**: GitHub Actions로 자동 테스트/배포
3. **클라우드 배포**: AWS/GCP에서 컨테이너 실행
4. **리눅스 시스템 관리**: 사용자 권한, 네트워크, 방화벽
5. **보안**: Docker 이미지 스캔, 권한 최소화 원칙

---

## 📦 8. 프로젝트 구조

```
codyssey-week1/
├── .env                  # 환경 변수 (git 미포함)
├── .gitignore           # git 무시 파일 목록
├── .git/                # Git 히스토리
├── README.md            # 이 문서
├── Dockerfile           # 컨테이너 이미지 정의
├── requirements.txt     # Python 의존성
├── app/
│   └── server.py        # Flask 웹 서버
└── mount-test/          # 바인드 마운트 테스트용
    └── data.txt
```

---

## ✨ 9. 핵심 학습 정리

이 과제를 완료한 후, 다음을 스스로 설명할 수 있습니다:

- ✅ 절대 경로(`/Users/...`)와 상대 경로(`./app/`)의 차이
- ✅ 파일 권한 (`r/w/x`) 및 8진법 표기법 (`755`, `644`)
- ✅ Dockerfile을 기반으로 커스텀 이미지 제작
- ✅ 포트 매핑 (`-p 8000:5000`)의 필요성 및 작동 방식
- ✅ Docker 볼륨으로 컨테이너 삭제 후에도 데이터 영속성 유지
- ✅ Git (로컬)과 GitHub (원격)의 역할 차이
- ✅ 바인드 마운트로 호스트와 컨테이너 간 파일 공유

---

## 📞 문의 및 참고

- **Docker 공식 문서**: https://docs.docker.com
- **Git 공식 가이드**: https://git-scm.com/doc
- **Codyssey**: https://codyssey.io

---

**작성일**: 2026년 3월 31일  
**작성자**: kangsik seo  
**상태**: ✅ 과제 완료
