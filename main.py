from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from google import genai
from google.genai import types
import uvicorn

app = FastAPI()

# Serve static files correctly
app.mount("/static", StaticFiles(directory="static"), name="static")

# Serve index.html manually


@app.get("/")
def read_index():
    return FileResponse("static/index.html")


# Gemini client
client = genai.Client(api_key="YOUR_API_KEY")

ALLOWED_ITEMS = {
    "mobile", "laptop", "tablet", "battery", "charger", "wire",
    "circuit-board", "motherboard", "hard-disk", "keyboard",
    "mouse", "monitor", "cpu", "power-supply", "other"
}


@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    image_bytes = await file.read()

    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[
            types.Part.from_bytes(
                data=image_bytes,
                mime_type=file.content_type,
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

    result = response.text.strip().lower()

    if result not in ALLOWED_ITEMS:
        result = "other"

    return JSONResponse({"item": result})


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
