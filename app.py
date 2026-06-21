import streamlit as st

from rag.retriever import retrieve_context
from crew.crew_runner import run_enterprise_assistant
from mcp.sqlite_tool import get_project_manager
from evaluation.ragas_eval import evaluate_response

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Enterprise Knowledge Assistant",
    layout="wide"
)

st.title("🤖 Enterprise Knowledge Assistant")

st.markdown("""
### CrewAI + RAG + MCP + RAGAS

Ask questions against enterprise knowledge documents.
""")

# =====================================================
# USER INPUT
# =====================================================

question = st.text_input(
    "Ask a question",
    placeholder="What is the leave policy?"
)

# =====================================================
# SUBMIT
# =====================================================

if st.button("Submit"):

    if not question.strip():
        st.warning("Please enter a question.")
        st.stop()

    # =================================================
    # RAG RETRIEVAL
    # =================================================

    st.subheader("📚 Retrieved Context")

    try:

        contexts = retrieve_context(question)

        if not contexts:
            st.warning("No context found.")
            contexts = []

        for index, context in enumerate(contexts, start=1):

            with st.expander(f"Context {index}"):

                st.write(context)

    except Exception as e:

        st.error(f"RAG Error: {str(e)}")

        contexts = []

    # =================================================
    # MCP DATA
    # =================================================

    st.subheader("🗄 MCP Data")

    try:

        mcp_data = get_project_manager("Phoenix")

        st.json(mcp_data)

    except Exception as e:

        st.error(f"MCP Error: {str(e)}")

        mcp_data = {}

    # =================================================
    # CREWAI EXECUTION
    # =================================================

    st.subheader("🤖 CrewAI Workflow")

    try:

        with st.spinner("Running CrewAI Agents..."):

            result = run_enterprise_assistant(question)

    except Exception as e:

        st.error(f"CrewAI Error: {str(e)}")

        st.stop()

    # =================================================
    # FINAL ANSWER
    # =================================================

    st.subheader("✅ Final Answer")

    st.write(result)

    # =================================================
    # RAGAS EVALUATION
    # =================================================

    try:

        scores = evaluate_response(
            question=question,
            answer=str(result),
            contexts=contexts
        )

    except Exception as e:

        st.error(f"RAGAS Error: {str(e)}")

        scores = {
            "faithfulness": 0,
            "answer_relevancy": 0,
            "context_precision": 0,
            "context_recall": 0
        }

    st.subheader("📊 RAGAS Evaluation")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Faithfulness",
            scores.get("faithfulness", 0)
        )

        st.metric(
            "Answer Relevancy",
            scores.get("answer_relevancy", 0)
        )

    with col2:

        st.metric(
            "Context Precision",
            scores.get("context_precision", 0)
        )

        st.metric(
            "Context Recall",
            scores.get("context_recall", 0)
        )

    # =================================================
    # INTERPRETATION
    # =================================================

    st.subheader("📈 Evaluation Interpretation")

    if scores.get("faithfulness", 0) >= 0.8:

        st.success(
            "High faithfulness: Answer is grounded in retrieved context."
        )

    else:

        st.warning(
            "Low faithfulness: Answer may contain hallucinations."
        )

    if scores.get("answer_relevancy", 0) >= 0.8:

        st.success(
            "Answer is highly relevant to the user's question."
        )

    else:

        st.warning(
            "Answer relevance is below expected threshold."
        )

    if scores.get("context_precision", 0) >= 0.8:

        st.success(
            "Retrieved documents are highly relevant."
        )

    else:

        st.warning(
            "Some retrieved documents may be irrelevant."
        )

    if scores.get("context_recall", 0) >= 0.8:

        st.success(
            "Context retrieval covered most required information."
        )

    else:

        st.warning(
            "Important context may be missing."
        )

    st.success("✅ Evaluation Complete")