import streamlit as st
import pandas as pd
import google.generativeai as genai
import plotly.express as px

# -----------------------------
# PAGE CONFIGURATION
# -----------------------------
st.set_page_config(
    page_title="AI Customer Complaint Analyzer",
    page_icon="📋",
    layout="wide"
)

# -----------------------------
# CUSTOM CSS
# -----------------------------
st.markdown("""
<style>

/* Entire App Background */
.stApp{
    background: #0B0B0B;
}

/* Main Container */
.block-container{
    background:#161616;
    padding:2rem;
    margin-top:20px;
    border-radius:18px;
    border:1px solid #2A2A2A;
    box-shadow:0px 10px 35px rgba(0,0,0,0.55);
}

/* Sidebar */
section[data-testid="stSidebar"]{
    background:#111111;
    border-right:1px solid #2B2B2B;
}

/* Sidebar Text */
section[data-testid="stSidebar"] *{
    color:white !important;
}

/* Main Text */
html, body, [class*="css"]{
    color:white;
}

/* Title */
h1{
    color:#FFFFFF;
    text-align:center;
    font-weight:700;
}

/* Headers */
h2,h3{
    color:#4EA8FF;
}

/* Paragraphs */
p{
    color:#D1D5DB;
}

/* Markdown Lists */
li{
    color:#D1D5DB;
}

/* Buttons */
div.stButton > button{
    background:#2563EB;
    color:white;
    font-size:18px;
    font-weight:bold;
    border-radius:10px;
    height:48px;
    width:100%;
    border:none;
    transition:0.25s;
}

div.stButton > button:hover{
    background:#1D4ED8;
    color:white;
}

/* Input Box */
.stTextInput input{
    background:#222222;
    color:white;
    border:1px solid #444444;
    border-radius:8px;
}

/* File Uploader */
[data-testid="stFileUploader"]{
    background:#1C1C1C;
    border:1px dashed #555;
    border-radius:10px;
    padding:15px;
}

/* DataFrames */
[data-testid="stDataFrame"]{
    border-radius:12px;
    overflow:hidden;
}

/* Expander */
.streamlit-expanderHeader{
    color:white;
    font-weight:bold;
}

/* Metrics */
.metric-box{
    padding:15px;
    background:#202020;
    border:1px solid #333333;
    border-radius:10px;
    text-align:center;
    font-size:18px;
    color:white;
}

/* Success/Warning/Error boxes */
.stAlert{
    border-radius:10px;
}

/* Make labels white */
label{
    color:white !important;
}

/* Horizontal rule */
hr{
    border-color:#333333;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# HEADER
# -----------------------------
st.title("📋 AI Customer Complaint Analyzer")

st.markdown("""
This application uses **Google Gemini AI** to automatically analyze customer complaints.

### Features

- 📂 Upload Complaint CSV
- 🤖 AI Complaint Categorization
- 🚨 Priority Detection
- 💬 AI Suggested Reply
- 📊 Analytics Dashboard
- 📈 Interactive Charts
- 📥 Download Results
""")

# -----------------------------
# SIDEBAR
# -----------------------------
st.sidebar.title("⚙ Settings")

st.sidebar.info("""
### Steps

1. Enter Gemini API Key

2. Upload CSV

3. Click Analyze

4. Download Results
""")

api_key = st.sidebar.text_input(
    "Gemini API Key",
    type="password"
)

if api_key:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-1.5-flash")

# -----------------------------
# FILE UPLOAD
# -----------------------------
uploaded_file = st.file_uploader(
    "📂 Upload Complaint CSV",
    type=["csv"]
)

# -----------------------------
# SAMPLE FORMAT
# -----------------------------
with st.expander("📄 Expected CSV Format"):

    sample = pd.DataFrame({
        "Complaint":[
            "My order has not arrived.",
            "Refund has not been processed.",
            "The product is damaged.",
            "Payment failed but money deducted."
        ]
    })

    st.dataframe(sample, use_container_width=True)

# -----------------------------
# AI FUNCTION
# -----------------------------
def analyze_complaint(text):

    prompt = f"""
You are an AI Customer Support Assistant.

Analyze the complaint below.

Return ONLY in this format.

Category:
Priority:
Reply:

Possible Categories

Delivery
Refund
Payment
Product Quality
Technical Issue
Customer Service
Account
Other

Priority

High
Medium
Low

Complaint

{text}
"""

    response = model.generate_content(prompt)

    output = response.text.strip().split("\n")

    category = ""
    priority = ""
    reply = ""

    for line in output:

        if line.startswith("Category:"):
            category = line.replace("Category:","").strip()

        elif line.startswith("Priority:"):
            priority = line.replace("Priority:","").strip()

        elif line.startswith("Reply:"):
            reply = line.replace("Reply:","").strip()

    return category, priority, reply

# -----------------------------
# START PROCESSING
# -----------------------------
if uploaded_file is not None:

    if not api_key:

        st.warning("Please enter your Gemini API Key.")

        st.stop()

    df = pd.read_csv(uploaded_file)

    if "Complaint" not in df.columns:

        st.error("CSV must contain a column named Complaint.")

        st.stop()

    st.subheader("Uploaded Complaints")

    st.dataframe(df, use_container_width=True)

    analyze = st.button("🚀 Analyze Complaints")
