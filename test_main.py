from google import genai
from google.genai import types

with open('battery.webp', 'rb') as f:
    image_bytes = f.read()

client = genai.Client(api_key="")

response = client.models.generate_content(
    model='gemini-3-flash-preview',
    contents=[
        types.Part.from_bytes(
            data=image_bytes,
            mime_type='image/jpeg',
        ),
        """
        Identify the electronic waste item in this image.

        Respond with ONLY ONE WORD from the following list:
        mobile
        laptop
        tablet
        battery
        charger
        wire
        circuit-board
        motherboard
        hard-disk
        keyboard
        mouse
        monitor
        cpu
        power-supply
        other

        Rules:
        - Output ONE word only
        - Use lowercase
        - No explanation
        - No punctuation
        """
    ]
)

print(response.text)
