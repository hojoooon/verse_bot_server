# Bible Verse Recommendation API

성경 구절 추천 API 서버입니다. 사용자의 메시지를 분석하여 상황에 맞는 성경 구절을 추천합니다.

## 주요 기능

- 사용자 메시지 기반 성경 구절 추천
- OpenAI GPT-4o-mini 모델을 활용한 지능형 추천
- JSON 형식의 구조화된 응답 (책 이름, 장, 절, 본문, 설명)
- FastAPI 기반의 RESTful API

## 기술 스택

- **Framework**: FastAPI
- **AI Model**: OpenAI GPT-4o-mini
- **Language**: Python 3.x
- **Dependencies**:
  - fastapi
  - uvicorn
  - openai
  - python-dotenv

## 설치 방법

1. 저장소 클론
```bash
git clone <repository-url>
cd verse_bot_server
```

2. 필요한 패키지 설치
```bash
pip install -r requirements.txt
```

3. 환경 변수 설정
`.env` 파일을 생성하고 OpenAI API 키를 설정합니다:
```
OPENAI_API_KEY=your_openai_api_key_here
```

## 실행 방법

```bash
uvicorn main:app --reload
```

서버는 기본적으로 `http://localhost:8000`에서 실행됩니다.

## API 사용법

### 성경 구절 추천

**Endpoint**: `POST /recommend_verse`

**Request Body**:
```json
{
  "message": "힘든 시기를 겪고 있어요"
}
```

**Response**:
```json
{
  "result": {
    "book_name": "요한복음",
    "chapter": "16",
    "section": "33",
    "verse": "세상에서는 너희가 환난을 당하나 담대하라 내가 세상을 이기었노라",
    "explanation": "어려운 시기에도 용기를 잃지 말고 담대하게 나아가라는 위로의 말씀입니다."
  }
}
```

## API 문서

서버 실행 후 다음 URL에서 자동 생성된 API 문서를 확인할 수 있습니다:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## 프로젝트 구조

```
verse_bot_server/
├── main.py              # FastAPI 애플리케이션 메인 파일
├── requirements.txt     # Python 패키지 의존성
├── .env                 # 환경 변수 설정 (OpenAI API 키)
└── README.md           # 프로젝트 문서
```

## 주요 함수

### `extract_json(text: str)`
OpenAI 응답에서 JSON 데이터를 추출하는 유틸리티 함수입니다. 정규표현식을 사용하여 텍스트에서 JSON 객체를 찾아 파싱합니다.

### `recommend_verse(user_message: UserMessage)`
사용자 메시지를 받아 적절한 성경 구절을 추천하는 메인 API 엔드포인트입니다. GPT-4o-mini 모델을 사용하여 상황에 맞는 구절과 설명을 생성합니다.