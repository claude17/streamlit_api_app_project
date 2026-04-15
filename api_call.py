from google import genai
from google.genai import types
from gtts import gTTS
import io
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

# response
def generate(parts):
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[types.Content(parts=parts)])
    return response


# note generator

# def note_genrator(images):

#     prompt = """Summarize the picture in note format at max 100 words
#     make sure to add necessary markdown to differentiate different section"""
#     response = client.models.generate_content(
#         model = "gemini-3-flash-preview",
#         contents = [images,prompt]
#     )

#     return response.text

def note_generator(images):
    prompt = (
        "Summarize the picture(s) in note format (max 100 words). "
        "Use markdown headings/bullets to separate sections."
    )

    parts = [types.Part(text=prompt)]

    for image in images:  # images from st.file_uploader(..., accept_multiple_files=True)
        parts.append(
            types.Part(
                inline_data=types.Blob(
                    mime_type=image.type,   # "image/png" or "image/jpeg"
                    data=image.getvalue(),  # raw bytes (no base64)
                )
            )
        )

    response = generate(parts)
    return response.text


def audio_transcription(text):

    text = text.replace("#","")
    text = text.replace("*","")

    speech = gTTS(text, lang='en', slow=False)
    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)
    return audio_buffer


def quiz_generator(images,difficulty):
    prompt = f"""Generate few quiz questions based on the difficulty.
    difficulty: {difficulty}
    - show the quiz difficulty
    - Use markdown to seperate sections.
    - Add correct answer after the quiz.
    """

    parts = [types.Part(text=prompt)]

    for image in images:  # images from st.file_uploader(..., accept_multiple_files=True)
        parts.append(
            types.Part(
                inline_data=types.Blob(
                    mime_type=image.type,   # "image/png" or "image/jpeg"
                    data=image.getvalue(),  # raw bytes (no base64)
                )
            )
        )

    response = generate(parts)
    return response.text

