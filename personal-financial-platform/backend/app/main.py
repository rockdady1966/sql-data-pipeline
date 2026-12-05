from fastapi import FastAPI

app = FastAPI(
    title="Financial Intelligence API"
)

@app.get('/health')
async def health():
    return {'status': 'healthy'}
