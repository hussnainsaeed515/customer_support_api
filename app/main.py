from fastapi import FastAPI
app=FastAPI(title="support_ticket_api")
@app.get("/health")
def health():
    return {"status": "ok"}
    

