import json
import json
from pathlib import Path
from openai import OpenAI
from app.core.config import settings
from app.schemas.review import ReviewInput, ReviewOutput


class ReviewResponderAgent:
    """
    Agent untuk menganalisis ulasan dan membuat draf balasan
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
        self.prompt_path = Path(__file__).parent / "prompts" / "review_responder.prompt"
        self.system_prompt = self._load_system_prompt()

    def _load_system_prompt(self) -> str:
        """Memuat system prompt dari file"""
        if self.prompt_path.exists():
            with open(self.prompt_path, "r", encoding="utf-8") as f:
                return f.read()
        return ""

    def generate_reply(self, review_data: ReviewInput) -> ReviewOutput:
        """
        Menghasilkan draf balasan untuk ulasan
        """
        # Use alternative provider (mock, ollama, groq)
        if self.mode != "openai":
            result_data = self.provider.generate_review_reply({
                "business_name": review_data.business_name,
                "reviewer_name": review_data.reviewer_name,
                "rating": review_data.rating,
                "review_text": review_data.review_text,
            })
            return ReviewOutput(
                sentiment=result_data["sentiment"],
                keywords=result_data["keywords"],
                draft_reply=result_data["draft_reply"],
            )
        
        # OpenAI API mode
        user_message = json.dumps(
            {
                "business_name": review_data.business_name,
                "reviewer_name": review_data.reviewer_name,
                "rating": review_data.rating,
                "review_text": review_data.review_text,
            },
            ensure_ascii=False,
        )

        response = self.client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": user_message},
            ],
            temperature=0.7,
            response_format={"type": "json_object"},
        )

        ai_response = response.choices[0].message.content
        result_data = json.loads(ai_response)

        return ReviewOutput(
            sentiment=result_data["sentiment"],
            keywords=result_data["keywords"],
            draft_reply=result_data["draft_reply"],
        )


# Singleton instance
review_agent = ReviewResponderAgent()
