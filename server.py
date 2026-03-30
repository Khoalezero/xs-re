import os
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from contextlib import asynccontextmanager
from packages_top.xsschema import GenerateRequest, EmbedRequest
from packages.generate_text.src.core import generate_text
from packages.stream_text.src.core import stream_text
from packages.embed.src.core import embed
from packages_top.xsfetch import xsfetch

load_dotenv()

@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    await xsfetch.close()

app = FastAPI(title="AIRI Brain API", lifespan=lifespan)

@app.post("/v1/generate")
async def api_generate(request: GenerateRequest):
    try:
        res_obj = await generate_text(
            model=request.model,
            messages=request.messages,
            **(request.options or {})
        )
        return {"text": res_obj.text, "model": request.model}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/v1/stream")
async def api_stream(request: GenerateRequest):
    try:
        gen = stream_text(
            model=request.model,
            messages=request.messages,
            **(request.options or {})
        )
        return StreamingResponse(gen, media_type="text/plain")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/v1/embed")
async def api_embed(request: EmbedRequest):
    try:
        vector = await embed(model=request.model, input_text=request.input)
        return {"embedding": vector, "model": request.model}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", "7860"))
    uvicorn.run(app, host="0.0.0.0", port=port)
