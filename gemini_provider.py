import os
from nemoguardrails.llm.providers import register_llm_provider, LLM
from nemoguardrails.llm.types import LLMInput, LLMOutput

from google import genai

class GeminiLLM(LLM):
    def __init__(self, model: str = "gemini-1.5-flash"):
        super().__init__()
        self.model = model
        self.client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

    async def _acall(self, prompt: LLMInput) -> LLMOutput:
        """Async call to Gemini API"""
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt.messages[0].content
        )

        # Convert Gemini response to Nemoguardrails output
        text_output = response.candidates[0].content.parts[0].text
        return LLMOutput(output_text=text_output)

# Register Gemini provider
register_llm_provider("google", GeminiLLM)
