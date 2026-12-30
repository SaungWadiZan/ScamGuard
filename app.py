
import streamlit as st
import streamlit.components.v1 as components

from hybrid_detector import detect_hybrid
from knowledge_graph import build_knowledge_graph, visualize_graph


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="ScamGuard | Message Security",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# 2. CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #0b1120;
    color: #e5e7eb;
}

[data-testid="stSidebar"] {
    background-color: #111c30;
    border-right: 1px solid #263449;
}

[data-testid="stSidebar"] * {
    color: #e5e7eb;
}

.main-title {
    font-size: 36px;
    font-weight: 750;
    color: #f8fafc;
    margin-bottom: 4px;
}

.subtitle {
    color: #94a3b8;
    font-size: 15px;
    margin-bottom: 20px;
}

.section-description {
    color: #94a3b8;
    font-size: 14px;
}

div[data-testid="stMetric"] {
    background: #162238;
    border: 1px solid #293951;
    padding: 20px;
    border-radius: 12px;
}

div[data-testid="stMetricLabel"] {
    color: #aab8ca;
}

div[data-testid="stMetricValue"] {
    color: #f8fafc;
}

.stTextArea textarea {
    background-color: #162238;
    color: #f8fafc;
    border: 1px solid #35465e;
    border-radius: 10px;
}

.stButton button {
    background-color: #0d9488;
    color: white;
    border: none;
    border-radius: 9px;
    padding: 10px 22px;
    font-weight: 600;
    width: 100%;
}

.stButton button:hover {
    background-color: #0f766e;
    color: white;
}

div[data-testid="stExpander"] {
    background: #162238;
    border: 1px solid #293951;
    border-radius: 10px;
}

div[data-testid="stAlert"] {
    border-radius: 10px;
}

hr {
    border-color: #293951;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. HELPER FUNCTIONS
# ==========================================

def clear_analysis():

    st.session_state.pop("analysis_result", None)
    st.session_state.pop("analyzed_message", None)
    st.session_state["message_input"] = ""


def show_knowledge_graph(patterns, height=550):

    if not patterns:

        st.info(
            "No known suspicious patterns were detected. "
            "Therefore, there is no evidence graph to display."
        )

        return

    graph = build_knowledge_graph(patterns)

    graph_file = visualize_graph(graph)

    with open(graph_file, "r", encoding="utf-8") as file:

        html = file.read()

    components.html(
        html,
        height=height,
        scrolling=True
    )


def show_risk_result(risk, score):

    if risk == "High Risk":

        st.error("🚨 HIGH RISK MESSAGE")

    elif risk == "Medium Risk":

        st.warning("⚠️ MEDIUM RISK MESSAGE")

    else:

        st.success("✅ LOW RISK MESSAGE")

    st.markdown("#### Overall Risk Score")

    st.progress(
        max(0.0, min(score / 100, 1.0))
    )

    st.caption(
        "Risk score: " + str(round(score)) + " / 100"
    )


# ==========================================
# 4. SIDEBAR
# ==========================================

st.sidebar.markdown("# 🛡️ ScamGuard")

st.sidebar.caption("Bilingual Message Security")

st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Message Analysis",
        "Knowledge Graph",
        "About System"
    ]
)

st.sidebar.divider()

st.sidebar.markdown("### SYSTEM STATUS")

st.sidebar.success("Detection Engine Ready")

st.sidebar.caption(
    "Rule-Based Engine + Machine Learning"
)

st.sidebar.caption(
    "Supported Languages: Myanmar / English"
)

st.sidebar.divider()

st.sidebar.markdown("### DETECTION METHODS")

st.sidebar.markdown("""
- Rule-based pattern matching
- Character-level TF-IDF
- Logistic Regression
- Hybrid risk assessment
- Knowledge graph visualization
""")


# ==========================================
# 5. HEADER
# ==========================================

st.markdown(
    '<div class="main-title">🛡️ ScamGuard</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Bilingual Myanmar–English Scam Detection System'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# ==========================================
# 6. MESSAGE ANALYSIS PAGE
# ==========================================

if page == "Message Analysis":

    st.header("Message Security Analysis")

    st.markdown(
        '<div class="section-description">'
        'Analyze suspicious messages using rule-based detection '
        'and machine learning.'
        '</div>',
        unsafe_allow_html=True
    )

    st.write("")

    # Sample messages

    with st.expander("Try Sample Messages"):

        if st.button("English Scam Example"):

            st.session_state["message_input"] = (
                "Your bank account will be suspended. "
                "Send money immediately to verify your account."
            )

            st.rerun()

        if st.button("Myanmar Scam Example"):

            st.session_state["message_input"] = (
                "သင့်အကောင့်ပိတ်တော့မည်။ "
                "ယခုပင် ငွေလွှဲပေးပါ။"
            )

            st.rerun()

        if st.button("Mixed Language Example"):

            st.session_state["message_input"] = (
                "Your account ပိတ်တော့မည်။ "
                "Please send money now."
            )

            st.rerun()

        if st.button("Legitimate Message Example"):

            st.session_state["message_input"] = (
                "မနက်ဖြန် ကျောင်းတက်ရမည်။ "
                "Please attend your class."
            )

            st.rerun()

    message = st.text_area(
        "MESSAGE INPUT",
        height=180,
        placeholder=(
            "Paste your message here...\n\n"
            "Example: Your account will be suspended. "
            "Send money immediately."
        ),
        key="message_input"
    )

    col1, col2 = st.columns([3, 1])

    with col1:

        analyze = st.button(
            "🔍 Analyze Message",
            type="primary"
        )

    with col2:

        st.button(
            "Clear Analysis",
            on_click=clear_analysis
        )

    if analyze:

        st.session_state.pop("analysis_result", None)
        st.session_state.pop("analyzed_message", None)

        if not message.strip():

            st.warning("Please enter a message first.")

        else:

            try:

                with st.spinner(
                    "Analyzing message using hybrid detection..."
                ):

                    result = detect_hybrid(message)

                st.session_state["analysis_result"] = result

                st.session_state["analyzed_message"] = message

            except Exception as error:

                st.error(
                    "An error occurred during message analysis."
                )

                st.exception(error)

    # ======================================
    # DISPLAY RESULTS
    # ======================================

    if "analysis_result" in st.session_state:

        result = st.session_state["analysis_result"]

        analyzed_message = st.session_state["analyzed_message"]

        risk = result["risk_level"]

        score = result["risk_score"]

        rule_data = result["rule_based"]

        ml_data = result["machine_learning"]

        rule_score = rule_data["risk_score"]

        ml_probability = ml_data["scam_probability"]

        ml_prediction = ml_data["prediction"]

        patterns = rule_data["detected_patterns"]

        st.divider()

        st.header("Detection Results")

        with st.expander("View Analyzed Message"):

            st.write(analyzed_message)

        # Risk status

        show_risk_result(risk, score)

        st.write("")

        # Main metrics

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Final Risk Score",
            f"{score}/100"
        )

        col2.metric(
            "Rule-Based Score",
            f"{rule_score}/100"
        )

        col3.metric(
            "ML Scam Probability",
            f"{ml_probability}%"
        )

        st.divider()

        # Detection breakdown

        st.subheader("Detection Breakdown")

        left, right = st.columns(2)

        with left:

            st.markdown("### 📋 Rule-Based Engine")

            st.metric(
                "Rule Risk Score",
                f"{rule_score}/100"
            )

            if patterns:

                st.write("Detected suspicious patterns:")

                for pattern in patterns:

                    category = pattern["category"]

                    keyword = pattern["keyword"]

                    st.markdown(
                        "- **"
                        + category.replace("_", " ").title()
                        + "** — `"
                        + str(keyword)
                        + "`"
                    )

            else:

                st.info(
                    "No predefined suspicious patterns matched."
                )

        with right:

            st.markdown("### 🤖 Machine Learning")

            st.metric(
                "ML Prediction",
                str(ml_prediction).upper()
            )

            st.metric(
                "ML Scam Probability",
                f"{ml_probability}%"
            )

            st.caption(
                "Model: Character-level TF-IDF + "
                "Logistic Regression"
            )

        # ==================================
        # KNOWLEDGE GRAPH
        # ==================================

        st.divider()

        st.subheader("Knowledge-Based Evidence")

        st.markdown(
            '<div class="section-description">'
            'Visual representation of suspicious indicators '
            'identified in the message.'
            '</div>',
            unsafe_allow_html=True
        )

        try:

            show_knowledge_graph(patterns)

        except Exception as error:

            st.error(
                "Unable to display the knowledge graph."
            )

            st.exception(error)

        # ==================================
        # ANALYSIS SUMMARY
        # ==================================

        st.divider()

        st.subheader("Analysis Summary")

        if patterns:

            categories = set(
                pattern["category"]
                for pattern in patterns
            )

            st.write(
                "The system identified "
                + str(len(patterns))
                + " suspicious pattern matches across "
                + str(len(categories))
                + " categories."
            )

            st.write(
                "Detected categories: "
                + ", ".join(
                    category.replace("_", " ").title()
                    for category in categories
                )
            )

        else:

            st.write(
                "The rule-based engine did not identify "
                "any predefined suspicious indicators."
            )

        if risk == "High Risk":

            st.error(
                "Recommendation: Do not transfer money, "
                "share OTPs, or provide sensitive information "
                "until the sender is independently verified."
            )

        elif risk == "Medium Risk":

            st.warning(
                "Recommendation: Verify the sender and "
                "check any links or financial requests "
                "before taking action."
            )

        else:

            st.info(
                "No strong suspicious signals were identified. "
                "However, this does not guarantee that the "
                "message is safe."
            )

        st.caption(
            "Experimental prototype. Scores are not calibrated "
            "probabilities or proof of fraud. Always verify "
            "suspicious requests independently."
        )


# ==========================================
# 7. KNOWLEDGE GRAPH PAGE
# ==========================================

elif page == "Knowledge Graph":

    st.header("Scam Pattern Knowledge Graph")

    st.markdown(
        '<div class="section-description">'
        'Explore relationships between social engineering '
        'tactics and suspicious message indicators.'
        '</div>',
        unsafe_allow_html=True
    )

    st.write("")

    st.info(
        "This is an illustrative knowledge graph using "
        "predefined example patterns."
    )

    example_patterns = [
        {"category": "urgency", "keyword": "act now"},
        {"category": "financial_request", "keyword": "send money"},
        {"category": "personal_information", "keyword": "OTP"},
        {"category": "impersonation", "keyword": "bank officer"},
        {"category": "suspicious_reward", "keyword": "free gift"}
    ]

    try:

        show_knowledge_graph(
            example_patterns,
            height=650
        )

    except Exception as error:

        st.error("Unable to generate the knowledge graph.")

        st.exception(error)


# ==========================================
# 8. ABOUT SYSTEM PAGE
# ==========================================

elif page == "About System":

    st.header("About ScamGuard")

    st.write(
        "ScamGuard is an experimental bilingual "
        "Myanmar–English scam detection platform."
    )

    st.markdown(
        '<div class="section-description">'
        'An explainable hybrid approach combining '
        'knowledge-based rules and machine learning.'
        '</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.subheader("System Architecture")

    st.markdown("""
    **01. User Input**

    Receives messages in Myanmar, English or mixed language.

    **02. Rule-Based Detection**

    Identifies predefined scam patterns using keyword rules.

    **03. Machine Learning**

    Uses character-level TF-IDF and Logistic Regression
    to classify messages.

    **04. Hybrid Risk Assessment**

    Combines rule-based and machine learning scores
    into a final risk score.

    **05. Knowledge Graph**

    Visualizes suspicious indicators and their relationships.
    """)

    st.divider()

    st.subheader("Technologies")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        - Python
        - Streamlit
        - Pandas
        - Scikit-learn
        """)

    with col2:

        st.markdown("""
        - Character-level TF-IDF
        - Logistic Regression
        - NetworkX
        - PyVis
        """)

    st.divider()

    st.subheader("Supported Input")

    st.markdown("""
    - English messages
    - Burmese messages
    - Mixed Myanmar–English messages
    """)

    st.warning(
        "This is a research prototype. Its training dataset "
        "is small and its predictions require further "
        "evaluation before real-world use."
    )


# ==========================================
# 9. FOOTER
# ==========================================

st.divider()

st.caption(
    "SCAMGUARD | Bilingual Myanmar–English Scam Detection"
)

st.caption(
    "Experimental Knowledge Engineering Project"
)
