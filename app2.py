import os
import asyncio
import time
import resend

from dotenv import load_dotenv
from agents import Agent, Runner, trace, function_tool

load_dotenv(override=True)

# =========================
# RESEND CONFIG
# =========================
resend.api_key = os.getenv("RESEND_API_KEY")

# =========================
# EMAIL TOOL (FINAL STEP)
# =========================
sent_flag = False

@function_tool
def send_email(body: str, subject: str = "Sales Email"):
    global sent_flag

    if sent_flag:
        return {"status": "duplicate_blocked"}

    response = resend.Emails.send({
        "from": "onboarding@resend.dev",
        "to": "dgfilo123@gmail.com",
        "subject": subject,
        "html": body
    })

    sent_flag = True

    print("\n📧 EMAIL SENT SUCCESSFULLY")
    print("ID:", response.get("id"))

    return response


# =========================
# SALES AGENTS (TOOLS)
# =========================
instructions1 = "You write professional cold sales emails."
instructions2 = "You write funny engaging cold sales emails."
instructions3 = "You write short concise cold sales emails."

sales_agent1 = Agent("Professional", instructions1, model="gpt-4o-mini")
sales_agent2 = Agent("Funny", instructions2, model="gpt-4o-mini")
sales_agent3 = Agent("Short", instructions3, model="gpt-4o-mini")

tool1 = sales_agent1.as_tool("sales_agent1", "Write a cold email")
tool2 = sales_agent2.as_tool("sales_agent2", "Write a cold email")
tool3 = sales_agent3.as_tool("sales_agent3", "Write a cold email")


# =========================
# EMAIL MANAGER (HANDOFF TARGET)
# =========================
email_manager = Agent(
    name="Email Manager",
    instructions="""
You receive a final email.

You must:
1. Optionally improve subject
2. Ensure it's ready to send
3. Call send_email tool exactly ONCE
""",
    tools=[send_email],
    model="gpt-4o-mini"
)


# =========================
# SALES MANAGER (MAIN ORCHESTRATOR)
# =========================
sales_manager = Agent(
    name="Sales Manager",
    instructions="""
You are a Sales Manager.

Steps:
1. Use all 3 sales tools to generate emails
2. Pick the best one
3. HAND OFF the final email to Email Manager

Rules:
- Do NOT send email yourself
- Do NOT write final email manually
- Only use tools + handoff
""",
    tools=[tool1, tool2, tool3],
    handoffs=[email_manager],
    model="gpt-4o-mini"
)


# =========================
# MAIN PIPELINE
# =========================
async def main():

    start = time.time()

    message = "Write a cold sales email for SOC2 AI SaaS to a CEO"

    with trace("Full SDR System"):

        print("🚀 Starting pipeline...\n")

        result = await Runner.run(sales_manager, message)

        print("\n🏁 FINAL OUTPUT:\n")
        print(result.final_output)

    end = time.time()

    print("\n======================")
    print(f"⏱ Total Time: {end - start:.2f} seconds")
    print("======================")


# =========================
# RUN
# =========================
if __name__ == "__main__":
    asyncio.run(main())