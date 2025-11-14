# 🐳 LokalBoost AI - Tech Stack Documentation

## 📚 Complete Tech Stack Overview

Dokumentasi lengkap tentang teknologi yang digunakan dalam LokalBoost AI.

---

## 🎯 Stack Architecture

```
┌─────────────────────────────────────────────────┐
│              Frontend (Future)                  │
│         Next.js / React (Port 3000)             │
└────────────────┬────────────────────────────────┘
                 │ HTTP/REST
┌────────────────▼────────────────────────────────┐
│         FastAPI Backend (Port 8000)             │
│  • Auto-generated OpenAPI docs                  │
│  • Pydantic validation                          │
│  • Async request handling                       │
└─────┬──────────────────────────────────┬────────┘
      │                                  │
      │ Task Queue                       │ Direct Call
      │                                  │
┌─────▼──────────────┐         ┌────────▼─────────┐
│  Celery Worker     │         │   AI Providers   │
│  • Async tasks     │         │  • OpenAI GPT-4o │
│  • Background jobs │         │  • Groq API      │
└──────┬─────────────┘         │  • Ollama Local  │
       │                       │  • Mock Testing  │
       │ Broker                └──────────────────┘
┌──────▼─────────────┐
│  Redis (Port 6379) │
│  • Message queue   │
│  • Cache           │
└────────────────────┘
       │
┌──────▼──────────────┐
│ PostgreSQL (5432)   │
│ • Business data     │
│ • Reviews & replies │
│ • Social posts      │
└─────────────────────┘
```

---

## 🔧 Core Technologies

### 1. Backend Framework: FastAPI

**Version:** 0.104.1

**Why FastAPI?**
- ⚡ Sangat cepat (comparable dengan Node.js dan Go)
- 📚 Auto-generated interactive API docs (Swagger UI)
- ✅ Built-in data validation via Pydantic
- 🔄 Native async/await support
- 🎯 Type hints untuk better IDE support

**Key Features Used:**
```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="LokalBoost AI",
    description="AI-powered marketing automation for Indonesian SMEs",
    version="1.0.0"
)

# Automatic validation
class ReviewInput(BaseModel):
    business_name: str
    rating: int = Field(ge=1, le=5)  # 1-5 stars only
    review_text: str
```

**Endpoints:**
- `/docs` - Interactive Swagger UI
- `/redoc` - Alternative ReDoc documentation
- `/health` - Health check
- `/api/v1/reviews/generate` - Review reply generation
- `/api/v1/content/generate` - Social media content generation
- `/api/v1/ai/status` - AI provider status

---

### 2. Data Validation: Pydantic

**Version:** 2.5.0

**Why Pydantic?**
- 🛡️ Runtime type checking
- 🔄 Auto data conversion (str to int, etc)
- ⚙️ Settings management via environment variables
- 📝 JSON schema generation

**Usage Examples:**

```python
# Input validation
class ContentInput(BaseModel):
    business_name: str = Field(min_length=2, max_length=100)
    business_type: str
    promo_detail: str
    tone: str = Field(default="Ramah")

# Settings management
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DB_USER: str
    DB_PASS: str
    OPENAI_API_KEY: str
    AI_PROVIDER: str = "mock"
    
    class Config:
        env_file = ".env"
```

---

### 3. AI Framework: LangChain + Multi-Provider

**LangChain Version:** 0.0.339  
**LangChain-OpenAI:** 0.0.2

**Why LangChain?**
- 🔗 Chain multiple AI calls together
- 📝 Prompt template management
- 🧠 Memory management (future: conversation history)
- 🔌 Easy integration with various LLM providers

**Custom Multi-Provider Implementation:**

Kami mengimplementasi **strategy pattern** untuk mendukung 4 AI providers:

```python
class ReviewResponderAgent:
    def __init__(self):
        provider = settings.AI_PROVIDER.lower()
        
        if provider == "openai":
            self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
            self.mode = "openai"
        elif provider == "groq":
            from app.agents.groq_provider import create_groq_provider
            self.provider = create_groq_provider(settings.GROQ_API_KEY)
            self.mode = "groq"
        elif provider == "ollama":
            from app.agents.ollama_provider import ollama_provider
            self.provider = ollama_provider
            self.mode = "ollama"
        else:  # mock
            from app.agents.alternative_ai import mock_ai_provider
            self.provider = mock_ai_provider
            self.mode = "mock"
```

**Supported Providers:**

| Provider | Cost | Speed | Quality | Use Case |
|----------|------|-------|---------|----------|
| OpenAI GPT-4o | $0.50/1K | ~2s | ⭐⭐⭐⭐⭐ | Production |
| Groq API | Free 6K/day | ~1s | ⭐⭐⭐⭐⭐ | MVP/Beta |
| Ollama | Free unlimited | ~3s | ⭐⭐⭐⭐ | Development |
| Mock | Free | Instant | ⭐⭐ | Testing |

---

### 4. Database: PostgreSQL + SQLAlchemy

**PostgreSQL Version:** 15  
**SQLAlchemy Version:** 2.0.23

**Why PostgreSQL?**
- 🏆 Most advanced open-source RDBMS
- 🔍 Full-text search support
- 📊 JSON/JSONB support
- 🧩 pgvector extension untuk vector similarity (future)

**ORM Models:**

```python
from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship

class Business(Base):
    __tablename__ = "businesses"
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    business_type = Column(String(50))
    location = Column(String(100))
    
    reviews = relationship("Review", back_populates="business")
    social_posts = relationship("SocialPost", back_populates="business")

class Review(Base):
    __tablename__ = "reviews"
    
    id = Column(Integer, primary_key=True)
    business_id = Column(Integer, ForeignKey("businesses.id"))
    reviewer_name = Column(String(100))
    rating = Column(Integer)  # 1-5
    review_text = Column(Text)
    
    business = relationship("Business", back_populates="reviews")
    reply = relationship("ReviewReply", uselist=False, back_populates="review")
```

**Database Migrations:** Alembic (belum dijalankan di MVP)

```bash
# Future commands
alembic init alembic
alembic revision --autogenerate -m "Initial tables"
alembic upgrade head
```

---

### 5. Task Queue: Celery + Redis

**Celery Version:** 5.3.4  
**Redis Version:** 7

**Why Celery?**
- 🚀 Distributed task processing
- ⏰ Scheduled tasks (cron-like)
- 🔄 Retry logic
- 📊 Task monitoring

**Why Redis?**
- ⚡ In-memory speed
- 💬 Pub/Sub messaging
- 🗄️ Cache storage
- 🔒 Simple, reliable

**Celery Configuration:**

```python
# app/worker/celery_app.py
from celery import Celery

celery_app = Celery(
    "lokalboost",
    broker="redis://redis:6379/0",
    backend="redis://redis:6379/0"
)

celery_app.conf.update(
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='Asia/Jakarta',
    enable_utc=True,
)
```

**Task Examples:**

```python
@celery_app.task(name="generate_review_reply")
def generate_review_reply_task(review_data: dict):
    """Background task untuk generate reply"""
    agent = ReviewResponderAgent()
    result = agent.generate_reply(ReviewInput(**review_data))
    # Save to database
    return result.dict()

# Call from API endpoint
@router.post("/reviews/generate-async")
async def generate_async(review_data: ReviewInput):
    task = generate_review_reply_task.delay(review_data.dict())
    return {"task_id": task.id, "status": "processing"}
```

---

### 6. Containerization: Docker + Docker Compose

**Docker Services:**

```yaml
services:
  api:          # FastAPI application
  db:           # PostgreSQL database
  redis:        # Redis cache & message broker
  worker:       # Celery worker
```

**Benefits:**
- 🔒 Isolated environment
- 📦 Easy deployment
- 🔄 Consistent across machines
- 🚀 One-command setup (`docker-compose up`)

**Port Mapping:**

| Service | Internal | External | Purpose |
|---------|----------|----------|---------|
| API | 8000 | 8000/8001/8002 | REST API |
| PostgreSQL | 5432 | 5432/5433/5434 | Database |
| Redis | 6379 | 6379/6380/6381 | Cache/Queue |

---

## 🔐 Security Best Practices

### Environment Variables
```bash
# .env (NEVER commit to git)
DB_USER=lokalboost
DB_PASS=supersecretpassword123
OPENAI_API_KEY=sk-proj-xxxxx
AI_PROVIDER=groq
```

### .gitignore
```
.env
__pycache__/
*.pyc
.pytest_cache/
.coverage
```

---

## 📊 Data Flow: Request Lifecycle

### Synchronous Flow (Simple)
```
1. User sends POST /api/v1/reviews/generate
2. FastAPI validates input via Pydantic
3. Endpoint calls ReviewResponderAgent directly
4. Agent calls AI provider (OpenAI/Groq/Ollama)
5. Parse JSON response
6. Return to user immediately
```

### Asynchronous Flow (Production)
```
1. User sends POST /api/v1/reviews/generate-async
2. FastAPI validates input
3. Push task to Celery via Redis
4. Return 202 Accepted with task_id
5. Celery worker picks up task
6. Worker calls AI provider
7. Save result to PostgreSQL
8. User polls GET /api/v1/tasks/{task_id} for result
```

---

## 🚀 Performance Optimizations

### 1. Connection Pooling
```python
# SQLAlchemy connection pool
engine = create_engine(
    DATABASE_URL,
    pool_size=10,
    max_overflow=20,
    pool_pre_ping=True  # Check connection health
)
```

### 2. Redis Caching (Future)
```python
import redis

cache = redis.Redis(host='redis', port=6379)

def get_cached_reply(review_text: str):
    key = f"reply:{hash(review_text)}"
    cached = cache.get(key)
    if cached:
        return json.loads(cached)
    return None
```

### 3. Async Database Queries (Future)
```python
from sqlalchemy.ext.asyncio import create_async_engine

engine = create_async_engine(
    "postgresql+asyncpg://user:pass@localhost/dbname"
)
```

---

## 📚 Additional Libraries

### HTTP Client
- **httpx** - Modern async HTTP client untuk external API calls

### Utilities
- **python-dotenv** - Load .env files
- **pydantic-settings** - Settings management

### Database Driver
- **psycopg2-binary** - PostgreSQL adapter untuk Python

---

## 🎓 Learning Resources

**FastAPI:**
- Official Docs: https://fastapi.tiangolo.com
- Tutorial: https://fastapi.tiangolo.com/tutorial

**LangChain:**
- Docs: https://python.langchain.com
- Cookbook: https://github.com/langchain-ai/langchain/tree/master/cookbook

**SQLAlchemy:**
- ORM Tutorial: https://docs.sqlalchemy.org/en/20/tutorial/

**Celery:**
- User Guide: https://docs.celeryq.dev/en/stable/userguide/

---

## 🔮 Future Enhancements

### Phase 2: Vector Database
```python
# pgvector for semantic search
from pgvector.sqlalchemy import Vector

class BusinessMemory(Base):
    __tablename__ = "business_memories"
    
    id = Column(Integer, primary_key=True)
    business_id = Column(Integer, ForeignKey("businesses.id"))
    memory_text = Column(Text)
    embedding = Column(Vector(1536))  # OpenAI embedding size
```

### Phase 3: WebSocket for Real-time Updates
```python
from fastapi import WebSocket

@app.websocket("/ws/tasks/{task_id}")
async def websocket_endpoint(websocket: WebSocket, task_id: str):
    await websocket.accept()
    # Stream task progress
```

### Phase 4: Rate Limiting
```python
from slowapi import Limiter

limiter = Limiter(key_func=get_remote_address)

@app.post("/api/v1/reviews/generate")
@limiter.limit("10/minute")
async def generate_review():
    ...
```

---

**Last Updated:** November 14, 2025  
**Version:** 1.0.0
