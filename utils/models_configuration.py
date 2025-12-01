from google.adk.models.google_llm import Gemini
from google.genai import types


retry_config = types.HttpRetryOptions(
    attempts=5,  # Maximum retry attempts
    exp_base=7,  # Delay multiplier
    initial_delay=1,  # Initial delay before first retry (in seconds)
    http_status_codes=[429, 500, 503, 504]  # Retry on these HTTP errors
)

model_gemini_25_flash_lite = Gemini(
    model="gemini-2.5-flash-lite",
    retry_options=retry_config
)

model_gemini_25_pro = Gemini(
    model="gemini-2.5-pro",
    retry_options=retry_config
)

model_gemini_3_pro_preview = Gemini(
    model="gemini-3-pro-preview",
    retry_options=retry_config
)