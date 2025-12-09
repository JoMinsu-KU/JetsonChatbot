# 🤖 Gemini API 챗봇 (Streamlit)

Google Gemini API와 Streamlit을 사용한 대화형 AI 챗봇 애플리케이션입니다. 실시간 스트리밍 응답과 대화 기록 유지 기능을 제공합니다.

## ✨ 주요 기능

- **실시간 스트리밍 응답**: 타이핑 효과와 함께 응답이 실시간으로 표시됩니다 (커서 효과 ▌)
- **대화 기록 유지**: 세션 동안 대화 내용이 유지되어 문맥을 이해한 답변을 제공합니다
- **시스템 프롬프트 설정**: `config.py`에서 AI의 역할과 답변 스타일을 커스터마이즈할 수 있습니다
- **생성 파라미터 조정**: Temperature, Max Output Tokens 등 응답 생성 파라미터 설정 가능
- **사용자 친화적 UI**: Streamlit 기반의 깔끔한 웹 인터페이스

## 📋 사전 요구 사항

- Python 3.8 이상
- Google AI Studio API 키 ([Google AI Studio](https://aistudio.google.com/)에서 발급)

## 🚀 설치 방법

### 1. 프로젝트 클론 또는 다운로드

```bash
git clone <repository-url>
cd <project-directory>
```

### 2. 가상 환경 생성 (권장)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. 필요한 패키지 설치

```bash
pip install -r requirements.txt
```

## 🚀 Jetson Nano / Linux 원클릭 설치

리눅스 환경(Jetson Orin Nano 등)에서 다음 명령어로 간편하게 설치하고 실행할 수 있습니다.

1. **설치 스크립트 실행**
   ```bash
   chmod +x setup.sh
   ./setup.sh
   ```
   - 설치 과정에서 Google API Key를 입력할 수 있습니다.
   - 자동으로 가상환경을 생성하고 필요한 라이브러리를 설치합니다.

2. **앱 실행**
   ```bash
   ./run.sh
   ```
   - 가상환경 활성화 및 Streamlit 앱 실행이 자동으로 처리됩니다.

## ⚙️ 환경 설정

### API 키 설정

1. 프로젝트 루트 디렉토리에 `.env` 파일을 생성합니다.

2. 다음 내용을 입력합니다:

```ini
GOOGLE_API_KEY=your-api-key-here
```

> ⚠️ **주의**: `.env` 파일에는 민감한 정보가 포함되어 있으므로, 버전 관리 시스템(git 등)에 커밋하지 마세요.

### 시스템 프롬프트 커스터마이즈

`config.py` 파일의 `SYSTEM_INSTRUCTION` 변수를 수정하여 AI의 역할, 답변 스타일, 전문 분야 등을 설정할 수 있습니다.

```python
SYSTEM_INSTRUCTION = """
    당신은 [역할]입니다.
    
    ## 주요 역할
    - 역할 1
    - 역할 2
    
    ## 답변 스타일
    - 스타일 1
    - 스타일 2
"""
```

### 생성 파라미터 설정

`app.py`의 `generate_response_stream()` 함수에서 다음 파라미터를 조정할 수 있습니다:

| 파라미터 | 기본값 | 설명 |
|---------|--------|------|
| `temperature` | 0.7 | 응답의 창의성 조절 (0.0~1.0, 높을수록 창의적) |
| `max_output_tokens` | 2048 | 최대 응답 토큰 수 |
| `top_p` | 0.8 | 누적 확률 기반 샘플링 |
| `top_k` | 40 | 상위 K개 토큰에서 샘플링 |

## ▶️ 실행 방법

다음 명령어로 애플리케이션을 실행합니다:

```bash
streamlit run app.py
```

실행 후 터미널에 표시되는 URL(기본: `http://localhost:8501`)을 웹 브라우저에서 열어 챗봇을 사용합니다.

## 📁 파일 구조

```
.
├── app.py              # 메인 Streamlit 애플리케이션
├── config.py           # 설정 파일 (시스템 프롬프트, API 키 로드)
├── requirements.txt    # Python 의존성 패키지 목록
├── .env                # 환경 변수 파일 (API 키 저장)
└── README.md           # 프로젝트 설명 문서
```

### 각 파일 설명

| 파일 | 설명 |
|------|------|
| `app.py` | Streamlit UI, 대화 관리, Gemini API 스트리밍 호출 로직 |
| `config.py` | 시스템 프롬프트 정의, 환경 변수 로드, 설정 검증 |
| `requirements.txt` | streamlit, google-genai, python-dotenv 등 의존성 |
| `.env` | GOOGLE_API_KEY 환경 변수 저장 (git에 포함하지 않음) |

## 🔧 문제 해결

### API 호출 오류
- `.env` 파일의 API 키가 정확한지 확인하세요.
- API 키가 유효하고 활성화되어 있는지 Google AI Studio에서 확인하세요.

### 모듈 import 오류
- 가상 환경이 활성화되어 있는지 확인하세요.
- `pip install -r requirements.txt`로 패키지를 다시 설치해보세요.

### 응답이 느린 경우
- 네트워크 연결 상태를 확인하세요.
- `max_output_tokens` 값을 낮추면 응답 속도가 빨라질 수 있습니다.

## 📝 라이선스

이 프로젝트는 교육 및 연구 목적으로 자유롭게 사용할 수 있습니다.

## ⚠️ 주의사항

- 이 애플리케이션은 Google Gemini API를 사용하므로 사용량에 따라 과금이 발생할 수 있습니다.
- API 키가 유출되지 않도록 주의하세요.