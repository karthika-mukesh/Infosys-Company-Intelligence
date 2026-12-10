
import streamlit as st
import sqlite3
import pandas as pd
import json
import re
from pathlib import Path

# --------------------------------------------------
# 1. CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "database" / "infosys_company_intelligence.db"

st.set_page_config(
    page_title="Ask Infosys | Intelligence Assistant",
    page_icon="🤖",
    layout="wide"
)

# --------------------------------------------------
# 2. DATABASE CONNECTION
# --------------------------------------------------

@st.cache_data(ttl=60)
def get_database_tables():
    if not DB_PATH.exists():
        return []

    with sqlite3.connect(DB_PATH) as conn:
        result = pd.read_sql_query(
            "SELECT name FROM sqlite_master "
            "WHERE type='table' AND name NOT LIKE 'sqlite_%'",
            conn
        )

    return result["name"].tolist()


def get_table_data(table_name):
    # Table names come from the database table list.
    if table_name not in get_database_tables():
        return pd.DataFrame()

    with sqlite3.connect(DB_PATH) as conn:
        return pd.read_sql_query(
            f'SELECT * FROM "{table_name}" LIMIT 1000',
            conn
        )


# --------------------------------------------------
# 3. QUESTION PROCESSING
# --------------------------------------------------

STOPWORDS = {
    "who", "what", "when", "where", "which", "is",
    "are", "the", "a", "an", "of", "in", "on",
    "to", "for", "show", "me", "tell", "about",
    "give", "list", "please", "does", "do", "and"
}

SYNONYMS = {
    "ceo": "chief executive officer",
    "cfo": "chief financial officer",
    "hr": "human resources",
    "founder": "founders",
    "service": "services",
    "leader": "leadership"
}


def prepare_question(question):
    question = question.lower()

    for short_form, full_form in SYNONYMS.items():
        question = re.sub(
            rf"\b{re.escape(short_form)}\b",
            full_form,
            question
        )

    words = re.findall(r"[a-zA-Z0-9]+", question)

    return [
        word for word in words
        if word not in STOPWORDS and len(word) > 1
    ]


# --------------------------------------------------
# 4. SEARCH DATABASE RECORDS
# --------------------------------------------------

def search_database(question):

    keywords = prepare_question(question)
    tables = get_database_tables()

    results = []

    if not keywords:
        return results

    for table in tables:

        df = get_table_data(table)

        for _, row in df.iterrows():

            record = row.fillna("").astype(str).to_dict()

            searchable_text = (
                table + " " +
                " ".join(record.keys()) + " " +
                " ".join(record.values())
            ).lower()

            score = sum(
                2 if keyword in searchable_text else 0
                for keyword in keywords
            )

            if score > 0:
                results.append({
                    "table": table,
                    "score": score,
                    "record": record
                })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:10]


# --------------------------------------------------
# 5. ANSWER GENERATION
# --------------------------------------------------

def generate_answer(question, results):

    if not results:
        return (
            "I couldn't find a matching record in the current "
            "Infosys database. Try using a different keyword "
            "or check the Database Explorer."
        )

    top = results[:5]

    answer = (
        f"I found {len(results)} matching records in the "
        "Infosys Company Intelligence database.\n\n"
    )

    answer += "**Relevant information:**\n"

    for item in top:
        record = item["record"]

        important_fields = [
            (key, value)
            for key, value in record.items()
            if value and key.lower() not in {
                "id", "job_id"
            }
        ][:5]

        answer += f"\n**Source table: {item['table']}**\n"

        for key, value in important_fields:
            answer += f"- {key.replace('_', ' ').title()}: {value[:250]}\n"

    answer += (
        "\n*These results are retrieved from the project's "
        "stored database records. Please verify important "
        "details using the original source documents.*"
    )

    return answer


# --------------------------------------------------
# 6. DASHBOARD DESIGN
# --------------------------------------------------

st.markdown("""
<style>
.stApp {
    background-color: #101827;
}
.main-title {
    font-size: 34px;
    font-weight: 800;
    color: #63C7FF;
}
.subtitle {
    color: #B8C7D9;
    font-size: 16px;
}
</style>
""", unsafe_allow_html=True)

st.markdown(
    '<div class="main-title">🤖 Ask Infosys</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your interactive, '
    'database-grounded company intelligence assistant</div>',
    unsafe_allow_html=True
)

st.divider()

# --------------------------------------------------
# 7. DATABASE STATUS
# --------------------------------------------------

tables = get_database_tables()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Database Status", "Connected" if tables else "Unavailable")

with col2:
    st.metric("Available Tables", len(tables))

with col3:
    st.metric("Assistant Mode", "Data-backed Search")

st.divider()

# --------------------------------------------------
# 8. SAMPLE QUESTIONS
# --------------------------------------------------

st.subheader("💡 Try asking")

examples = [
    "Who is the CEO of Infosys?",
    "Who is the CFO?",
    "Show leadership records",
    "What services does Infosys provide?",
    "Show company research information"
]

for question in examples:
    if st.button(question, use_container_width=True):
        st.session_state["pending_question"] = question

# --------------------------------------------------
# 9. CHAT INTERFACE
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_question" not in st.session_state:
    st.session_state.pending_question = ""

user_question = st.chat_input(
    "Ask anything about Infosys..."
)

if user_question:
    st.session_state.pending_question = user_question

if st.session_state.pending_question:

    question = st.session_state.pending_question
    st.session_state.pending_question = ""

    results = search_database(question)
    answer = generate_answer(question, results)

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "results": results
    })

# Display chat history

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant":

            results = message.get("results", [])

            if results:

                with st.expander("🔎 View matching database records"):

                    for index, item in enumerate(results, start=1):

                        st.markdown(
                            f"**{index}. Source table: {item['table']}**"
                        )

                        st.json(item["record"])

# --------------------------------------------------
# 10. FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Infosys Company Intelligence Platform | "
    "Stage-X Space Data Analyst Assessment | "
    "Powered by Python, Streamlit, Pandas and SQLite"
)
