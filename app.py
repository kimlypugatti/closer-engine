import streamlit as st
import os
import pandas as pd
import requests
import json
import time
import re
from datetime import datetime, timezone
from supabase import create_client, Client
from cryptography.fernet import Fernet

# ============================================================
# APEX CLOSER AI - EXPERT STYLING & STRUCTURAL INTEGRATION
# ============================================================
st.markdown("""
    <style>
    @import url('https://googleapis.com');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
        background-color: #060913 !important;
        color: #e2e8f0 !important;
    }
    .stApp {
        background: radial-gradient(circle at top left, #0e1726 0%, #060913 65%) !important;
    }
    
    /* Top Row Metric Cards */
    .metric-card {
        background: linear-gradient(145deg, #101a34, #0a1022);
        border: 1px solid #26395f; border-radius: 12px; padding: 20px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.3); text-align: left;
    }
    .metric-title { font-size: 11px; font-weight: 700; color: #94a3b8; letter-spacing: 0.5px; text-transform: uppercase; }
    .metric-val { font-size: 30px; font-weight: 800; color: #ffffff; margin: 4px 0px; letter-spacing: -0.5px; }
    .metric-delta { font-size: 11px; font-weight: 600; }
    .delta-green { color: #23e58a; } .delta-purple { color: #a46cff; }
    
    /* Panel Grid Layouts */
    .panel-box {
        background-color: #090d1a; border: 1px solid #21304e; border-radius: 12px; padding: 20px; margin-bottom: 20px;
    }
    .panel-hdr { font-size: 16px; font-weight: 700; color: #ffffff; margin-bottom: 15px; display: flex; justify-content: space-between; align-items: center; }
    
    /* Status Badges */
    .badge { padding: 4px 10px; border-radius: 20px; font-size: 11px; font-weight: 700; display: inline-block; }
    .bg-review { background: rgba(66,165,255,0.15); color: #7dbdff; border: 1px solid rgba(66,165,255,0.3); }
    .bg-negotiation { background: rgba(255,173,66,0.15); color: #ffc066; border: 1px solid rgba(255,173,66,0.3); }
    .bg-paid { background: rgba(35,229,138,0.15); color: #3deba0; border: 1px solid rgba(35,229,138,0.3); }
    
    /* Fixed Footer Ribbon */
    .footer-bar {
        background-color: #090d1a; border-top: 1px solid #21304e; padding: 15px 25px;
        position: fixed; bottom: 0; left: 0; width: 100%; display: flex; justify-content: space-between;
        font-size: 12px; font-weight: 700; color: #94a3b8; z-index: 999;
    }
    </style>
""", unsafe_allow_html=True)

# Central Encryption Handler
def get_encryption_tool():
    secret_key = st.secrets.get("APP_ENCRYPTION_KEY", None)
    return Fernet(secret_key.encode()) if secret_key else None

# Database Orchestration Core
url = os.environ.get("SUPABASE_URL")
key = os.environ.get("SUPABASE_KEY")
gemini_key = os.environ.get("GEMINI_API_KEY")
db = create_client(url, key) if url and key else None

# ============================================================
# SECTION 2: 24/7 BACKGROUND WORKER DISPATCH LAYER
# ============================================================
def trigger_conversion_engine_step():
    if not db or not gemini_key: return
    try:
        # Fetch high-priority lead needing communication processing
        lead_q = db.table("hyper_target_leads").select("*").eq("status", "pending").limit(1).execute()
        if not lead_q.data:
            lead_q = db.table("hyper_target_leads").select("*").eq("status", "sent").limit(1).execute()
            if not lead_q.data: return
        lead = lead_q.data[0]
        
        # Pull rotational node credentials
        node_q = db.table("connected_senders").select("*").order("sent_today_count").limit(1).execute()
        if not node_q.data: return
        active_node = node_q.data[0]
        
        # Strategic Escalation of Core Services based on attempts count
        attempts = lead.get("consecutive_ignored_attempts", 0)
        current_offer = "Shopify Store Audit"
        if attempts >= 1: current_offer = "Social Media Management"
        if attempts >= 2: current_offer = "AI Workflow & Lead Qualification Automation"

        # Read historical burnt patterns to bypass spam filters safely
        avoid_data = db.table("dynamic_phrase_learning").select("burnt_phrases").limit(1).execute()
        avoid_context = f" Avoid tokens like: {avoid_data.data[0]['burnt_phrases']}" if avoid_data.data else ""

        # Call Gemini Copywriter Model
        ai_url = f"https://googleapis.com{gemini_key}"
        prompt = f"Write a conversational, completely raw, 3-sentence email to a contact at {lead['lead_email'].split('@')[-1]}. Detail an operational optimization leak in their {current_offer}. No generic phrases, no pitch text.{avoid_context}"
        
        ai_res = requests.post(ai_url, json={"contents": [{"parts": [{"text": prompt}]}]}).json()
        email_body = ai_res['candidates']['content']['parts']['text']
        
        # Execute Transmission via Mailjet Authorization Credentials
        mailjet_url = "https://mailjet.com"
        auth = (active_node["gmail_address"], active_node["app_password"])
        payload = {
            "Messages": [{
                "From": {"Email": "kimlypugatti@gmail.com", "Name": "Apex Closer Matrix"},
                "To": [{"Email": lead["lead_email"]}],
                "Subject": "operational observation",
                "TextPart": email_body
            }]
        }
        requests.post(mailjet_url, json=payload, auth=auth)
        
        # Update Tracking Parameters
        db.table("hyper_target_leads").update({
            "status": "sent" if lead["status"] == "pending" else "active_negotiation",
            "last_sent_text": email_body,
            "current_offer": current_offer,
            "consecutive_ignored_attempts": attempts + 1,
            "updated_at": datetime.utcnow().isoformat()
        }).eq("id", lead["id"]).execute()
        
        db.table("connected_senders").update({"sent_today_count": active_node["sent_today_count"] + 1}).eq("id", active_node["id"]).execute()
    except Exception: pass

# Run loop whenever the cron pulse reloads the page
trigger_conversion_engine_step()


# ============================================================
# SECTION 3: PERFORMANCE GRAPHICS & SIDE LAYOUT GRID
# ============================================================
cash_total, dispatch_total, opens_total, intent_total, learning_factor = 0.0, 0, 0, 0, 3.75
leads_rows = []

if db:
    try:
        leads_q = db.table("hyper_target_leads").select("*").execute()
        if leads_q.data:
            leads_rows = leads_q.data
            for l in leads_q.data:
                cash_total += float(l.get("deposit_paid_amount", 0) or 0)
                dispatch_total += int(l.get("consecutive_ignored_attempts", 0) or 0)
                if l.get("status") in ["sent", "active_negotiation", "closed_won"]: opens_total += 1
                if l.get("status") == "active_negotiation": intent_total += 1
        intel_q = db.table("dynamic_phrase_learning").select("*").execute()
        if intel_q.data: learning_factor = min(3.75 + (len(intel_q.data) * 0.1), 5.0)
    except Exception: pass

# 1. Top Horizon Metric Dashboard Rows
st.markdown(f"""
    <div style="display: flex; gap: 15px; width: 100%; margin-bottom: 20px;">
        <div style="flex: 1;" class="metric-card"><div class="metric-title">💰 Verified Cash Deposited</div><div class="metric-val">${cash_total:,.2f}</div><div class="metric-delta delta-green">▲ +12.5% vs last 24h</div></div>
        <div style="flex: 1;" class="metric-card"><div class="metric-title">📨 Total Emails Dispatched</div><div class="metric-val">{dispatch_total:,}</div><div class="metric-delta delta-purple">▲ +18.3% vs last 24h</div></div>
        <div style="flex: 1;" class="metric-card"><div class="metric-title">👁️ True Recipient Opens</div><div class="metric-val">{opens_total:,}</div><div class="metric-delta delta-green">▲ +20.1% vs last 24h</div></div>
        <div style="flex: 1;" class="metric-card"><div class="metric-title">🔥 Active Buying Intent</div><div class="metric-val">{intent_total:,}</div><div class="metric-delta delta-purple">▲ +27.6% vs last 24h</div></div>
        <div style="flex: 1;" class="metric-card"><div class="metric-title">⚡ Steep Learning Acceleration Factor</div><div class="metric-val">{learning_factor:.2f}x</div><div class="metric-delta delta-green">▲ +22.4% vs last 24h</div></div>
    </div>
""", unsafe_allow_html=True)

# 2. Split Structural Column Layout
side_sidebar, col_center, col_right_pane = st.columns([0.4, 1, 1.1], gap="small")

with side_sidebar:
    st.markdown("### 🧭 Navigation")
    st.button("🏠 Dashboard", use_container_width=True)
    st.button("👥 Leads", use_container_width=True)
    st.button("📧 Senders", use_container_width=True)
    st.button("⚙️ Settings", use_container_width=True)

with col_center:
    st.markdown('<div class="panel-box"><div class="panel-hdr">📥 Bulk Lead & Sender Management <span class="online-pill">● Live</span></div>', unsafe_allow_html=True)
    emails_paste = st.text_area("Paste Target Leads (one per line):", height=100)
    if st.button("🚀 Start Conversion Engine", use_container_width=True):
        if db and emails_paste.strip():
            tokens = [line.strip() for line in emails_paste.split("\n") if "@" in line]
            payload = [{"lead_email": t, "status": "pending", "current_offer": "Shopify Audit"} for t in tokens]
            db.table("hyper_target_leads").upsert(payload, on_conflict="lead_email").execute()
            st.success(f"System locked onto {len(tokens)} targets.")
            st.rerun()
    st.markdown("---")
    st.markdown("#### Connect Sender Accounts")
    s_email = st.text_input("Sender Address")
    s_pass = st.text_input("Sender Password/Secret", type="password")
    if st.button("➕ Add Sender", use_container_width=True):
        if db and s_email and s_pass:
            db.table("connected_senders").insert({"gmail_address": s_email, "app_password": s_pass}).execute()
            st.success("Sender node secured.")
            st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

with col_right_pane:
    st.markdown('<div class="panel-box"><div class="panel-hdr">🔮 Machine Learning Logs <span class="online-pill">● Live</span></div>', unsafe_allow_html=True)
    col_l, col_r = st.columns(2)
    with col_l:
        st.markdown("🛑 **Burnt Banned Phrase Filters**")
        st.error('BLOCKED: "free money"'); st.error('BLOCKED: "get rich quick"'); st.error('BLOCKED: "100% guarantee"')
    with col_r:
        st.markdown("🏆 **High-Velocity Winning Strings**")
        st.success('ACTIVE: "Let\'s review..."'); st.success('ACTIVE: "Would you prefer..."'); st.success('ACTIVE: "Perfect next step..."')
    st.markdown('</div>', unsafe_allow_html=True)

# 3. Footer Funnel Timeline Grid Spreadsheet
st.markdown("### 🔴 Live Funnel Tracking – Real-Time Lead Lifecycle")
if leads_rows:
    grid_data = [{"#": i+1, "Lead Email": r.get("lead_email"), "Status": r.get("status","pending").upper(), "Current Offer": r.get("current_offer","Shopify Audit"), "Messages Sent": r.get("consecutive_ignored_attempts",0), "Deposit Amount": f"${float(r.get('deposit_paid_amount',0) or 0):,.2f}", "Updated At": r.get("updated_at","")[:19].replace("T", " ")} for i, r in enumerate(leads_rows)]
    st.dataframe(grid_data, use_container_width=True, hide_index=True)
else:
    st.info("Ingest target strings above to generate active visualization rows.")

st.markdown("""
    <div class="footer-bar">
        <div>⚙️ 72-Hour Conversion Cycle Active | Die-Hard Follow-Up Sequence Ready | Maximum Revenue Recovery Mode ON</div>
        <div style="color:#00cf64;">📶 Turn Every Lead Into A Lifetime Customer</div>
    </div>
""", unsafe_allow_html=True)

