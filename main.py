from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
import uvicorn

from agent import run_agent
from excel_generator import generate_excel
from email_sender import send_email

app = FastAPI(title="ClientIQ API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Request model ─────────────────────────────────────
class ClientIQRequest(BaseModel):
    transcript: str
    recipient_emails: List[str]

# ── Response model ────────────────────────────────────
class ClientIQResponse(BaseModel):
    status: str
    company_name: str
    excel_filename: str
    email_sent: bool
    parameters_filled: int

# ══════════════════════════════════════════════════════
# MAIN ENDPOINT
# ══════════════════════════════════════════════════════
@app.post("/run", response_model=ClientIQResponse)
async def run_clientiq(request: ClientIQRequest):
    try:
        # ── Step 1: Run Agent ─────────────────────────
        print("\n🚀 ClientIQ Agent Started...")
        print("─" * 40)
        
        results = run_agent(
            transcript=request.transcript
        )

        company_name = results["company_info"].get("Company", "Unknown")
        print(f"\n✅ Agent complete — {len(results['parameters'])} parameters filled")

        # ── Step 2: Generate Excel ────────────────────
        print("\n📊 Generating Excel report...")
        excel_file = generate_excel(results)
        print(f"✅ Excel saved: {excel_file}")

        # ── Step 3: Send Email ────────────────────────
        print("\n📧 Sending email to team...")
        email_sent = send_email(
            excel_filename=excel_file,
            company_info=results["company_info"],
            recipient_emails=request.recipient_emails
        )

        print("\n🎉 ClientIQ Complete!")
        print("─" * 40)

        return ClientIQResponse(
            status="success",
            company_name=company_name,
            excel_filename=excel_file,
            email_sent=email_sent,
            parameters_filled=len(results["parameters"])
        )

    except Exception as e:
        print(f"❌ Error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# ── Health check ──────────────────────────────────────
@app.get("/")
async def root():
    return {
        "status": "ClientIQ is running 🚀",
        "version": "1.0.0"
    }

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)