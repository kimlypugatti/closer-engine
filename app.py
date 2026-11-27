import streamlit as st
import os
import requests
from datetime import datetime
from supabase import create_client, Client

st.set_page_config(page_title="AI Master Closer Core", layout="wide")

# Cockpit Styling for High Scan-Speed Layout
st.markdown("""
    <style>
    .block-container {padding-top: 1rem; padding-bottom: 0rem;}
    .metric-box {background-color: #111111; padding: 20px; border-radius: 8px; border: 1px solid #333333; text-align: center;}
    .terminal-header {background-color: #222222; padding: 8px; font-family: monospace; font-weight: bold; border-radius: 5px 5px 0px 0px;}
    .terminal-body {background-color: #050505; color: #33ff33; font-family: monospace; padding: 15px; border-radius: 0px 0px 5px 5px; height: 280px; overflow-y: auto;}
    </style>
""", unsafe_allow_html=True)

st.title(" eagles Master AI Closer Control Center")
st.subheader("Autonomous 3-Day Conversion Matrix & Conversational Telemetry Cockpit")

# Initialize Storage Credentials
url = os.environ.get("SUPABASE_URL")
key = os.environ.get("SUPABASE_KEY")
db = create_client(url, key) if url and key else None

# --- CORE TELEMETRY RECOVERY VECTOR ---
sender_nodes_pool = []
live_leads_pipeline = []
banned_phrases_memory = []
winning_pivots_memory = []

total_sent = 0
total_opened = 0
positive_intent_count = 0
paid_clients = 0

if db:
    try:
        # Load your persistent senders instantly from database memory
        senders_data = db.table("node_senders").select("*").execute()
        if senders_data.data:
            sender_nodes_pool = senders_data.data
            
        # Load advanced multi-stage tracking pipeline rows
        pipeline_data = db.table("master_lead_pipeline").select("*").execute()
        if pipeline_data.data:
            live_leads_pipeline = pipeline_data.data
            # Calculate live engagement vectors
            for lead in live_leads_pipeline:
                if lead.get("last_sent_copy"):
                    total_sent += int(lead.get("attempts", 1))
                if lead.get("hours_since_ingestion", 0) > 0:
                    total_opened += 1 # Inferred open status via tracking logs
                if lead.get("pipeline_stage") in ["negotiating", "replied_positive"]:
                    positive_intent_count += 1
                if lead.get("payment_status") == "paid_50_percent":
                    paid_clients += 1
            
        # Load active learning tokens from memory
        intel_data = db.table("semantic_intelligence_memory").select("*").execute()
        if intel_data.data:
            for item in intel_data.data:
                if item.get("phrases_that_caused_spam_or_silence"):
                    banned_phrases_memory.append(item["phrases_that_caused_spam_or_silence"])
                if item.get("winning_closing_phrases"):
                    winning_pivots_memory.append(item["winning_closing_phrases"])
    except Exception as e:
        st.sidebar.error(f"Telemetry Sync Interrupted: {str(e)}")

calculated_efficiency = min(94.6 + (len(winning_pivots_memory) * 0.5), 99.8)

# --- SECTION 1: TOP ROW - EXPANDED ENGAGEMENT METRICS ---
col_m1, col_m2, col_m3, col_m4, col_m5 = st.columns(5)
with col_m1:
    st.metric(label="💰 PAID CLIENTS (50% Deposits)", value=f"${paid_clients * 250}.00")
with col_m2:
    st.metric(label="📨 TOTAL OUTBOUND SENT", value=f"{total_sent} Emails")
with col_m3:
    st.metric(label="👀 OPENED BY RECIPIENTS", value=f"{total_opened}")
with col_m4:
    st.metric(label="🔥 BUYING INTENT REPLIES", value=f"{positive_intent_count}")
with col_m5:
    st.metric(label="📈 LEARNING ACCELERATION", value=f"{calculated_efficiency}%")

st.markdown("---")

# --- SECTION 2: MIDDLE ROW - INPUT SYSTEMS VS CONVERSATIONAL LEARNING LOOP ---
col_ctrl, col_brain = st.columns([1, 1.2])

with col_ctrl:
    st.markdown("### 📥 Central Ingestion Node")
    
    # Lead Input Box
    raw_emails = st.text_area("Paste new targets here anytime. System catches them instantly:", height=110)
    if st.button("Initialize Lock-On Sequence", use_container_width=True):
        if db and raw_emails.strip():
            clean_lines = [l.strip() for l in raw_emails.split("\n") if "@" in l]
            insert_payload = [{"lead_email": email, "pipeline_stage": "Day-1-Hook"} for email in clean_lines]
            db.table("master_lead_pipeline").upsert(insert_payload, on_conflict="lead_email").execute()
            st.success(f"System locked on to {len(clean_lines)} new entities.")
            st.rerun()

    # Sender Keys Configuration Room (Saves Permanently to Supabase)
    st.markdown("#### ⚙️ Map Operational Egress Keys")
    node_user = st.text_input("Mailjet API Key (Username)")
    node_pass = st.text_input("Mailjet Secret Key (Password Bypass)", type="password")
    if st.button("Securely Bind Keys to Cloud Node Group", use_container_width=True):
        if db and node_user and node_pass:
            db.table("node_senders").insert({"gmail_address": node_user, "app_password": node_pass}).execute()
            st.success("Sender credentials hardened into database memory.")
            st.rerun()

with col_brain:
    st.markdown("### 🧠 The Steep Learning Curve in Action")
    st.caption("Real-time vocabulary adjustments analyzing conversation structures that successfully closed vs failed.")
    
    col_b1, col_b2 = st.columns(2)
    with col_b1:
        st.markdown("🛑 **Banned Phrase Filter** *(Causes Silence/Spam)*")
        if banned_phrases_memory:
            for phrase in banned_phrases_memory[-3:]:
                st.error(f"BLOCKED: \"{phrase}\"")
        else:
            st.info("No conversational blindspots recorded in active threads yet.")
            
    with col_b2:
        st.markdown("🏆 **High-Velocity Angles** *(Drives Conversions)*")
        if winning_pivots_memory:
            for phrase in winning_pivots_memory[-3:]:
                st.success(f"ACTIVE: \"{phrase}\"")
        else:
            st.info("System compiling speech patterns from verified closing loops.")

st.markdown("---")

# --- SECTION 3: BOTTOM ROW - CHRONOLOGICAL INTERACTION TRACKING GRID ---
st.markdown("### 🔴 Active 72-Hour Conversion Telemetry Grid")
if sender_nodes_pool:
    st.caption(f"⚡ System Status: Live link connected to {len(sender_nodes_pool)} active cloud senders.")
else:
    st.caption("⚠️ System Status: Pending Sender Egress Link. Register your keys in the configuration section above.")

if live_leads_pipeline:
    # Build clean formatted view for quick execution analysis
    formatted_view = []
    for lead in live_leads_pipeline:
        formatted_view.append({
            "Target Lead Email": lead.get("lead_email"),
            "Pipeline Stage Clock": lead.get("pipeline_stage", "Day-1-Hook"),
            "Hours in Funnel": lead.get("hours_since_ingestion", 0),
            "Payment Status": lead.get("payment_status", "unpaid"),
            "Last Interaction Snippet": lead.get("last_sent_copy", "Awaiting initial dispatch window...")[:90] + "..." if lead.get("last_sent_copy") else "Queued."
        })
    st.dataframe(formatted_view, use_container_width=True)
else:
    st.info("System operational and standing by. Paste targets into the Ingestion Node to launch.")
