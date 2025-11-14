import json
from pathlib import Path
from openai import OpenAI
from app.core.config import settings
from app.schemas.content import ContentInput, ContentOutput


class ContentCreatorAgent:
    """
    Agent untuk membuat draf konten media sosial
    """

    def __init__(self):
        # Dynamic provider selection based on config
        provider = settings.AI_PROVIDER.lower()
        
        if provider == "mock" or settings.OPENAI_API_KEY.startswith("sk-your-"):
            # Mock mode for testing
            from app.agents.alternative_ai import mock_ai_provider
            self.client = None
            self.mode = "mock"
            self.provider = mock_ai_provider
        elif provider == "ollama":
            # Ollama local open source
            from app.agents.ollama_provider import ollama_provider
            self.client = None
            self.mode = "ollama"
            self.provider = ollama_provider
        elif provider == "groq":
            # Groq API (free)
            from app.agents.groq_provider import create_groq_provider
            self.client = None
            self.mode = "groq"
            self.provider = create_groq_provider(settings.GROQ_API_KEY)
        else:
            # OpenAI API (default)
            self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
            self.mode = "openai"
            self.provider = None
        self.prompt_path = (
            Path(__file__).parent / "prompts" / "content_creator.prompt"
        )
        self.system_prompt = self._load_system_prompt()

    def _load_system_prompt(self) -> str:
        """Memuat system prompt dari file"""
        if self.prompt_path.exists():
            with open(self.prompt_path, "r", encoding="utf-8") as f:
                return f.read()
        return ""

    def generate_content(self, content_data: ContentInput) -> ContentOutput:
        """
        Menghasilkan draf konten media sosial
        """
        # Use alternative provider (mock, ollama, groq)
        if self.mode != "openai":
            result_data = self.provider.generate_social_content({
                "business_name": content_data.business_name,
                "business_type": content_data.business_type,
                "business_location": content_data.business_location,
                "promo_detail": content_data.promo_detail,
                "target_audience": content_data.target_audience,
                "tone": content_data.tone,
            })
            return ContentOutput(drafts=result_data["drafts"])
        
        # OpenAI API mode
        user_message = json.dumps(
            {
                "business_name": content_data.business_name,
                "business_type": content_data.business_type,
                "business_location": content_data.business_location,
                "promo_detail": content_data.promo_detail,
                "target_audience": content_data.target_audience,
                "tone": content_data.tone,
            },
            ensure_ascii=False,
        )

        response = self.client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": user_message},
            ],
            temperature=0.8,
            response_format={"type": "json_object"},
        )

        ai_response = response.choices[0].message.content
        result_data = json.loads(ai_response)

        return ContentOutput(drafts=result_data["drafts"])


# Singleton instance
content_agent = ContentCreatorAgent()
