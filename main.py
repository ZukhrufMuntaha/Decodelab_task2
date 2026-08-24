import os
import argparse

from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel, Field


# =========================================================
# 1. LOAD API KEY
# =========================================================

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found. Please add it to your .env file."
    )

client = genai.Client(api_key=API_KEY)


# =========================================================
# 2. PYDANTIC OUTPUT MODEL
# =========================================================

class MarketingCopy(BaseModel):

    headline: str = Field(
        description="A catchy marketing headline"
    )

    body: str = Field(
        description="The main marketing copy"
    )

    call_to_action: str = Field(
        description="A short call to action"
    )

    hashtags: list[str] = Field(
        description="Relevant hashtags without the # symbol"
    )


# =========================================================
# 3. DYNAMIC PROMPT
# =========================================================

def create_prompt(
    product_name,
    description,
    platform,
    tone
):

    prompt = f"""
You are a professional marketing copywriter.

Create marketing content for the following product.

Product Name:
{product_name}

Product Description:
{description}

Target Platform:
{platform}

Desired Tone:
{tone}

Platform Rules:

If the platform is Instagram:
- Make the content engaging and concise.
- Emojis are allowed.
- Include relevant hashtags.
- Focus on engagement and product appeal.

If the platform is LinkedIn:
- Keep the content professional.
- Focus on value and credibility.
- Avoid excessive emojis.
- Make the content informative and persuasive.

If the platform is Email:
- Make the content friendly and persuasive.
- Focus on product benefits.
- Include a clear call to action.
- Keep the message concise.

General Rules:
- Do not invent product features.
- Use only information provided in the product description.
- Adapt the writing to the requested tone.
- Make the content natural and engaging.
- Return structured marketing content.
"""

    return prompt


# =========================================================
# 4. GENERATE MARKETING COPY
# =========================================================

def generate_copy(
    product_name,
    description,
    platform,
    tone,
    temperature,
    top_p
):

    prompt = create_prompt(
        product_name,
        description,
        platform,
        tone
    )

    response = client.models.generate_content(

        # Keep the Gemini model that is working for you
        model="gemini-3.6-flash",

        contents=prompt,

        config=types.GenerateContentConfig(

            # Temperature: 0.1 - 2.0
            temperature=temperature,

            # Top-P: 0.0 - 1.0
            top_p=top_p,

            # Structured JSON output
            response_mime_type="application/json",

            response_schema=MarketingCopy
        )
    )

    return MarketingCopy.model_validate_json(
        response.text
    )


# =========================================================
# 5. COMMAND LINE ARGUMENTS
# =========================================================

parser = argparse.ArgumentParser(
    description="Automated Copywriting & Tone Transformer"
)


parser.add_argument(
    "--product",
    required=True,
    help="Product name"
)


parser.add_argument(
    "--description",
    required=True,
    help="Raw product description"
)


parser.add_argument(
    "--platform",
    required=True,
    choices=[
        "Instagram",
        "LinkedIn",
        "Email"
    ],
    help="Target platform"
)


parser.add_argument(
    "--tone",
    required=True,
    choices=[
        "Witty",
        "Professional",
        "Friendly",
        "Exciting",
        "Persuasive"
    ],
    help="Desired writing tone"
)


parser.add_argument(
    "--temperature",
    type=float,
    default=0.7,
    help="Creativity level (0.1 - 2.0)"
)


parser.add_argument(
    "--top-p",
    type=float,
    default=0.9,
    dest="top_p",
    help="Top-P value (0.0 - 1.0)"
)


args = parser.parse_args()


# =========================================================
# 6. INPUT VALIDATION
# =========================================================

if not 0.1 <= args.temperature <= 2.0:
    parser.error(
        "Temperature must be between 0.1 and 2.0"
    )


if not 0.0 <= args.top_p <= 1.0:
    parser.error(
        "Top-P must be between 0.0 and 1.0"
    )


# =========================================================
# 7. GENERATE RESULT
# =========================================================

result = generate_copy(

    product_name=args.product,

    description=args.description,

    platform=args.platform,

    tone=args.tone,

    temperature=args.temperature,

    top_p=args.top_p
)


# =========================================================
# 8. DISPLAY RESULT
# =========================================================

print("\n")
print("=" * 65)
print("          AUTOMATED COPYWRITING & TONE TRANSFORMER")
print("=" * 65)

print(f"\nProduct      : {args.product}")
print(f"Platform     : {args.platform}")
print(f"Tone         : {args.tone}")
print(f"Temperature  : {args.temperature}")
print(f"Top-P        : {args.top_p}")

print("\n" + "-" * 65)

print("\nHEADLINE:")
print(result.headline)

print("\nBODY:")
print(result.body)

print("\nCALL TO ACTION:")
print(result.call_to_action)

print("\nHASHTAGS:")
print(
    " ".join(
        "#" + tag
        for tag in result.hashtags
    )
)

print("\n" + "=" * 65)