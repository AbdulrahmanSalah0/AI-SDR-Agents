# 🤖 AI-Powered SDR System — Multi-Agent Cold Email Pipeline

> Built with **OpenAI Agents SDK** · **Resend** · **GPT-4o-mini**

---

## 📌 Overview

This project demonstrates two different architectural approaches to building a **multi-agent Sales Development Representative (SDR)** system that automatically generates, evaluates, and sends cold sales emails using AI agents.

Both apps target **ComplAI** — a SOC2 compliance AI SaaS — but differ fundamentally in their agentic design patterns.

---

## 🚀 App 1 — Tool-Based Orchestration (Simple Agent Workflow)

![App 1 Workflow](assets/app_1_workflow.png)

**How it works:**
1. The Sales Manager calls all 3 agent-tools (Professional, Funny, Short) to generate email drafts
2. The LLM compares all 3 drafts and picks the best one using its own judgment
3. Sales Manager calls `send_email()` directly to send the chosen email

**Key concept:** After each tool call, control **returns** to the Sales Manager. One agent handles everything — generate, evaluate, and send.

---

## 🔥 App 2 — Tool + Handoff Architecture (Advanced Agent System)

![App 2 Workflow](assets/app_2_workflow.png)

**How it works:**
1. Sales Manager calls all 3 agent-tools to generate drafts
2. LLM picks the best email
3. Sales Manager **hands off** the final email to a dedicated Email Manager
4. Email Manager refines the subject, polishes the copy, and calls `send_email()`

**Key concept:** With a handoff, control **transfers permanently** — the Sales Manager is done, and Email Manager takes full ownership.

---

## ⚖️ App 1 vs App 2 — Architecture Comparison

| Feature | App 1 — Tool-Based | App 2 — Tool + Handoff |
|---|---|---|
| **Design Pattern** | Agents as Tools + Function Tool | Agents as Tools + Agent Handoff |
| **Control Flow** | Returns to manager after each tool | Transfers permanently to Email Manager |
| **Separation of Concerns** | Low — one agent handles everything | High — roles are clearly separated |
| **Email Sending** | Sales Manager sends directly | Email Manager owns the send step |
| **Duplicate Protection** | Basic | `sent_flag` guard blocks double-sends |
| **Complexity** | Low — fast to build | Medium — more modular & extensible |
| **Best For** | Prototypes & simple pipelines | Production-grade agentic systems |
| **Observability** | Single trace | Nested trace per agent |

---

## 🧩 Agentic Design Patterns Used

### 1. Agents as Tools
Each sales agent is converted into a callable tool using `.as_tool()`, letting the orchestrator collect all outputs and reason over them:

```python
tool1 = sales_agent1.as_tool("professional_email", "Write a professional cold email")
tool2 = sales_agent2.as_tool("funny_email", "Write a funny cold email")
tool3 = sales_agent3.as_tool("short_email", "Write a short cold email")
```

### 2. Function Tools
The `send_email()` function is decorated with `@function_tool` to make it directly callable by agents:

```python
@function_tool
def send_email(body: str):
    resend.Emails.send({ ... })
```

### 3. Agent Handoff *(App 2 only)*
Instead of calling Email Manager as a tool, the Sales Manager hands off control entirely — it will not run again after the handoff:

```python
sales_manager = Agent(
    ...,
    handoffs=[email_manager]   # control transfers, does not return
)
```

### 4. Tracing
Both apps use `trace()` for full observability via OpenAI's trace dashboard:

```python
with trace("Cold Email Pipeline"):
    result = await Runner.run(sales_manager, message)
```

---

## 🧠 Workflow vs. Agent — What's the Difference?

The one line that turns this from a **deterministic workflow** into a true **agentic system**:

```python
instructions = "Compare all 3 emails and pick the BEST one using your judgment."
```

In a workflow, selection logic is hard-coded (e.g., always pick the longest, or use a fixed scoring function). Here, **the model itself decides** — exercising reasoning and judgment. That's what makes it an agent.

---

## 📁 Project Structure

```
sdr-project/
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
├── assets/
│   ├── app_1_workflow.png
│   └── app_2_workflow.png
├── app1/
│   └── app.py
└── app2/
    └── app.py
```

---

## ⚙️ Setup & Installation

### Prerequisites

- Python 3.10+
- OpenAI API key
- Resend API key

### Clone & Install

```bash
git clone https://github.com/yourusername/sdr-project.git
cd sdr-project
pip install -r requirements.txt
```

### Environment Variables

```bash
cp .env.example .env
```

Then fill in your keys:

```env
OPENAI_API_KEY=sk-your-openai-key-here
RESEND_API_KEY=re_your-resend-key-here
```

---

## 📦 Dependencies

```
openai-agents
resend
python-dotenv
```

Install with:

```bash
pip install -r requirements.txt
```

This solution is designed to balance accuracy, cost efficiency, and scalability, making it suitable for real-world AI agent pipelines.

---

## 🚀 Running the Apps

### App 1 — Tool-Based Pipeline

```bash
cd app1
python app.py
```

### App 2 — Tool + Handoff Pipeline

```bash
cd app2
python app.py
```

---

## 📊 Observability

Both apps are fully traced. After running, view the full execution tree at:

👉 **https://platform.openai.com/traces**

You'll see every tool call, agent decision, and handoff in real time.

---

## 🧪 Tech Stack

| Component | Technology |
|---|---|
| Agent Framework | OpenAI Agents SDK |
| LLM | GPT-4o-mini |
| Email Provider | Resend |
| Async Runtime | Python asyncio |
| Tracing | OpenAI Traces |
| Env Management | python-dotenv |

---

## 👤 About the Author

**Abdulrahman Salah** — AI Engineer  
Passionate about designing and building intelligent systems that combine LLMs, automation, and scalable backend architecture.

🔗 LinkedIn: [abdulrahman--salah](https://www.linkedin.com/in/abdulrahman--salah/)  
📧 Email: [abdulrahmansalah107@gmail.com](mailto:abdulrahmansalah107@gmail.com)
