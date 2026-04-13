Spring MVC 느낌을 유지하면서 FastAPI에 맞게 수정한 프로토타입 구조입니다.

## 구조

```text
app/
├─ main.py
├─ core/
│  ├─ config.py
│  └─ database.py
├─ common/
│  ├─ dependencies.py
│  ├─ exceptions.py
│  └─ responses.py
├─ todo/
│  ├─ router.py
│  ├─ service.py
│  ├─ repository.py
│  ├─ models.py
│  └─ schemas.py
└─ user/
   ├─ router.py
   ├─ service.py
   ├─ repository.py
   ├─ models.py
   └─ schemas.py
```

## 실행

```bash
python -m venv .venv
```

PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

설치:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

서버 실행:

```bash
python -m fastapi dev app/main.py
```

문서 확인:

- http://127.0.0.1:8000/docs
- http://127.0.0.1:8000/redoc

종료:

```bash
deactivate
```

## 설계 기준

- `main.py`: 앱 조립만 담당
- `core`: 설정, DB 연결
- `todo`, `user`: 기능별 모듈
- 각 모듈 내부에서 `router -> service -> repository -> model` 흐름 유지
- `schemas.py`: 요청/응답 DTO 역할
