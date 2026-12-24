
import streamlit as st
import os
from typing import TypedDict

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, START, END


# ==========================================
# 1. CONFIGURATION
# ==========================================

load_dotenv()

st.set_page_config(
    page_title="ScriptFlow AI",
    page_icon="🎬",
    layout="wide"
)


# ==========================================
# 2. LLM INITIALIZATION
# ==========================================

@st.cache_resource
def initialize_llm():

    if not os.getenv("GROQ_API_KEY"):
        raise ValueError("GROQ_API_KEY is missing from your .env file.")

    return ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0.7
)


# ==========================================
# 3. DEFINE GRAPH STATE
# ==========================================

class PipelineState(TypedDict, total=False):

    raw_input: str
    edited_text: str
    script_text: str
    final_output: str


# ==========================================
# 4. INITIALIZE LLM
# ==========================================

llm = initialize_llm()


# ==========================================
# 5. DEFINE GRAPH NODES
# ==========================================

def editor_node(state: PipelineState) -> dict:
    """Stage 1: Corrects grammar and improves clarity."""

    prompt = (
        "You are an expert copyeditor. Clean up the following raw text. "
        "Fix grammatical errors, spelling mistakes, and improve flow "
        "while keeping the original meaning intact. "
        "Return only the edited text.\n\n"
        f"Text:\n{state['raw_input']}"
    )

    response = llm.invoke(prompt)

    return {
        "edited_text": response.content.strip()
    }


def scriptwriter_node(state: PipelineState) -> dict:
    """Stage 2: Converts edited text into an engaging video script."""

    prompt = (
        "You are a charismatic YouTube content creator. "
        "Transform the following edited text into an engaging, "
        "punchy and conversational video script. "
        "Make it sound natural and passionate. "
        "Return only the script content.\n\n"
        f"Edited Text:\n{state['edited_text']}"
    )

    response = llm.invoke(prompt)

    return {
        "script_text": response.content.strip()
    }


def translator_node(state: PipelineState) -> dict:
    """Stage 3: Converts the script into natural Hinglish."""

    prompt = (
        "You are an expert content localizer for the Indian market. "
        "Convert the following script into natural, flowing Hinglish. "
        "Use a comfortable mixture of Hindi and English, "
        "like an intellectual Indian tech educator speaking naturally. "
        "Keep the energy high and preserve the original meaning. "
        "Return only the final Hinglish script.\n\n"
        f"Script:\n{state['script_text']}"
    )

    response = llm.invoke(prompt)

    return {
        "final_output": response.content.strip()
    }


# ==========================================
# 6. CREATE LANGGRAPH WORKFLOW
# ==========================================

graph = StateGraph(PipelineState)

# Add nodes
graph.add_node("editor", editor_node)
graph.add_node("scriptwriter", scriptwriter_node)
graph.add_node("translator", translator_node)

# Add sequential edges
graph.add_edge(START, "editor")
graph.add_edge("editor", "scriptwriter")
graph.add_edge("scriptwriter", "translator")
graph.add_edge("translator", END)

# Compile graph
app = graph.compile()


# ==========================================
# 7. STREAMLIT UI
# ==========================================

st.title("🎬 ScriptFlow AI")

st.markdown(
    "### Transform raw ideas into engaging video scripts."
)

st.caption(
    "Powered by LangGraph | Groq | Llama 3.3"
)

st.divider()


# ------------------------------------------
# SIDEBAR
# ------------------------------------------

with st.sidebar:

    st.title("🎬 ScriptFlow")

    st.write(
        "Your AI-powered content transformation assistant."
    )

    st.divider()

    st.subheader("⚡ Workflow")

    st.markdown("""
    **01 — Editor**

    Grammar correction and text refinement.

    **02 — Scriptwriter**

    Converts text into an engaging video script.

    **03 — Translator**

    Converts the script into natural Hinglish.
    """)

    st.divider()

    st.caption("Version 1.0 | LangGraph Pipeline")


# ------------------------------------------
# USER INPUT
# ------------------------------------------

st.subheader("📝 Your Raw Content")

raw_input = st.text_area(
    "Enter your text below:",
    placeholder=(
        "Example: AI agents are the future of tech. "
        "They can think, plan, and act on their own..."
    ),
    height=200,
    label_visibility="collapsed"
)

# Generate button
generate = st.button(
    "🚀 Generate Script",
    type="primary",
    use_container_width=True
)


# ------------------------------------------
# EXECUTE PIPELINE
# ------------------------------------------

if generate:

    if not raw_input.strip():

        st.warning("Please enter some text before generating.")

    else:

        try:

            with st.spinner(
                "Your AI pipeline is processing the content..."
            ):

                result = app.invoke({
                    "raw_input": raw_input
                })

            st.success("Content generated successfully!")

            st.divider()

            # ----------------------------------
            # STAGE 1: EDITOR
            # ----------------------------------

            st.subheader("✍️ Stage 1 — Edited Text")

            st.text_area(
                "Grammar-corrected content",
                value=result["edited_text"],
                height=150,
                key="edited_output"
            )

            st.divider()

            # ----------------------------------
            # STAGE 2: SCRIPTWRITER
            # ----------------------------------

            st.subheader("🎥 Stage 2 — Video Script")

            st.text_area(
                "Engaging video script",
                value=result["script_text"],
                height=200,
                key="script_output"
            )

            st.divider()

            # ----------------------------------
            # STAGE 3: TRANSLATOR
            # ----------------------------------

            st.subheader("🌐 Stage 3 — Hinglish Script")

            st.text_area(
                "Final Hinglish output",
                value=result["final_output"],
                height=250,
                key="final_output"
            )

            # ----------------------------------
            # DOWNLOAD OUTPUT
            # ----------------------------------

            st.download_button(
                label="📥 Download Final Script",
                data=result["final_output"],
                file_name="scriptflow_output.txt",
                mime="text/plain",
                use_container_width=True
            )

        except Exception as e:

            st.error(f"Pipeline Error: {str(e)}")


# ==========================================
# 8. FOOTER
# ==========================================

st.divider()

st.markdown(
    "<center>Built with ❤️ using LangGraph and Groq</center>",
    unsafe_allow_html=True
)
