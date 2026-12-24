# 🎬 ScriptFlow AI

### Transform Raw Ideas into Engaging Video Scripts

ScriptFlow AI is an AI-powered content transformation pipeline built using **LangGraph, LangChain, Groq, and Streamlit**.

It takes raw text as input and processes it through three specialized AI nodes to produce polished, engaging, and natural Hinglish video scripts.

---

## 🚀 Features

- **Text Editing:** Corrects grammatical errors, spelling mistakes, and improves readability.
- **Script Generation:** Transforms edited content into engaging, conversational video scripts.
- **Hinglish Translation:** Localizes scripts into natural, flowing Hinglish.
- **Sequential AI Workflow:** Uses LangGraph to connect and manage multiple AI processing stages.
- **Interactive UI:** Simple Streamlit interface for submitting text and viewing results.
- **Download Output:** Download the generated Hinglish script as a `.txt` file.

---

## 🧠 How It Works

ScriptFlow AI uses a sequential three-node LangGraph workflow.

```text
          USER INPUT
              |
              ▼
       ┌─────────────┐
       │   EDITOR    │
       │             │
       │ Grammar &   │
       │ Refinement  │
       └─────────────┘
              |
              ▼
       ┌─────────────┐
       │ SCRIPTWRITER│
       │             │
       │ Video Script│
       │ Generation  │
       └─────────────┘
              |
              ▼
       ┌─────────────┐
       │  TRANSLATOR │
       │             │
       │   Hinglish  │
       │ Localization│
       └─────────────┘
              |
              ▼
        FINAL OUTPUT
       Hinglish Script
```

### Pipeline Stages

| Node | Responsibility |
|---|---|
| Editor | Fixes grammar, spelling, and improves text flow. |
| Scriptwriter | Converts refined text into an engaging video script. |
| Translator | Converts the script into natural Hinglish. |

Each node receives the shared graph state, processes its respective task, and returns updated state fields.

---

## 🛠️ Tech Stack

- **Python** – Core programming language.
- **LangGraph** – Workflow orchestration and state management.
- **LangChain** – LLM integration.
- **Groq** – Fast LLM inference.
- **Llama 3.3 70B Versatile** – Language model.
- **Streamlit** – Interactive web interface.
- **Python-dotenv** – Environment variable management.

---

## 📂 Project Structure

```text
ScriptFlow/
│
├── app.py
│
├── .env
│
├── requirements.txt
│
└── README.md
```

---

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/ScriptFlow.git

cd ScriptFlow
```

### 2. Create a Virtual Environment

```bash
uv venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
uv pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from [Groq Console](https://console.groq.com/).

### 5. Run the Application

```bash
uv run streamlit run app.py
```

The application will open in your browser.

---

## 💻 Usage

1. Launch ScriptFlow AI.
2. Enter your raw text in the input area.
3. Click **Generate Script**.
4. Let the three AI nodes process your content.
5. Review the edited text, generated video script, and final Hinglish output.
6. Download your final script.

---

## 🔮 Future Improvements

- Multiple language translation options.
- Customizable writing tones and styles.
- Platform-specific script generation (YouTube, Instagram Reels, etc.).
- Individual node regeneration.
- AI-powered script quality evaluation.
- Conditional edges for iterative script refinement.
- Multi-agent content generation workflow.

---

## 🎯 Project Objective

The objective of ScriptFlow AI is to explore **multi-step LLM applications and graph-based AI workflows** using LangGraph.

It demonstrates how complex content generation tasks can be divided into smaller, specialized nodes and connected through a shared state.

---

## 👨‍💻 Author

**Abhinav Raj Srivastava**

AI/ML Enthusiast | Exploring Generative AI, LangChain & LangGraph

---

*Built with ❤️ using Python, LangGraph, and Groq.*