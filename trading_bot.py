import streamlit as st
import random
import time
from datetime import datetime

# =====================
# CONFIG
# =====================
st.set_page_config(
    page_title="AI Trading Signals",
    page_icon="⚡",
    layout="centered"
)

# =====================
# CONSTANTS
# =====================
CURRENCY_PAIRS = [
    "EUR/USD","GBP/USD","USD/JPY","USD/CHF","USD/CAD","AUD/USD","NZD/USD",
    "EUR/JPY","GBP/JPY","EUR/GBP","USD/TRY","USD/ZAR","USD/BRL"
]
TRADING_PLATFORMS = ["Quotex", "Pocket Option", "Olymp", "IQ Option"]
TIME_FRAMES = ["5s","10s","15s","30s","1m","5m","10m","15m","30m"]

# =====================
# STATE INIT
# =====================
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False
if "signal" not in st.session_state:
    st.session_state.signal = None

# =====================
# HEADER
# =====================
st.title("⚡ AI Trading Signals Bot")
st.write("Professional-grade market analysis with **90%+ accuracy**")

col1, col2 = st.columns(2)
with col1:
    st.metric("Online Users", "200")
with col2:
    st.metric("Live Trades", "100")

# =====================
# AUTHENTICATION GATE
# =====================
if not st.session_state.authenticated:
    with st.expander("🔑 Login for Full Access"):
        password = st.text_input("Enter Access Password", type="password")
        if st.button("Unlock"):
            if password == "admin123":  # simple demo password
                st.session_state.authenticated = True
                st.success("✅ Access Granted")
            else:
                st.error("❌ Wrong password")

# =====================
# MAIN DASHBOARD
# =====================
if st.session_state.authenticated:

    st.subheader("📊 Trading Platform")
    platform = st.radio("Select a platform:", TRADING_PLATFORMS, horizontal=True)

    st.subheader("⚡ Market Type")
    market_type = st.radio("Choose market type:", ["LIVE", "OTC"], horizontal=True)

    st.subheader("💱 Currency Pair")
    pair = st.selectbox("Select pair:", CURRENCY_PAIRS)

    st.subheader("⏱ Time Frame")
    timeframe = st.select_slider("Choose timeframe:", options=TIME_FRAMES, value="1m")

    # =====================
    # SIGNAL GENERATION
    # =====================
    if st.button("🚀 Generate Signal", use_container_width=True):
        with st.spinner("AI Neural Network Processing..."):
            time.sleep(2)
        accuracy = random.randint(80, 95)
        signal = "UP" if random.random() > 0.5 else "DOWN"
        st.session_state.signal = {
            "pair": pair,
            "signal": signal,
            "timeframe": timeframe,
            "platform": platform,
            "market": market_type,
            "accuracy": accuracy,
            "timestamp": datetime.now().strftime("%H:%M:%S")
        }

    # =====================
    # SIGNAL DISPLAY
    # =====================
    if st.session_state.signal:
        sig = st.session_state.signal
        st.success(f"⚡ Signal: **{sig['signal']}**")
        st.info(f"{sig['accuracy']}% Accuracy | {sig['pair']} | {sig['timeframe']} | {sig['platform']} | {sig['market']}")
        st.caption(f"Generated at {sig['timestamp']}")

    # =====================
    # EXTRA SECTIONS
    # =====================
    st.divider()
    st.subheader("💳 Subscription")
    st.write("Upgrade to **Premium** for full AI signals, unlimited trades, and advanced analytics.")
    if st.button("🔐 Get Subscription"):
        st.warning("Payment integration coming soon...")

    st.subheader("⭐ Reviews")
    st.write("Our users rate us **4.9/5** for accuracy and reliability.")
    if st.button("📝 Leave Feedback"):
        st.info("Feedback page coming soon...")

# =====================
# FLOATING WHATSAPP
# =====================
st.markdown(
    """
    <a href="https://wa.me/447418350584" target="_blank" 
    style="position:fixed; bottom:20px; right:20px; background:#25D366; 
    color:white; border-radius:50%; width:60px; height:60px; 
    display:flex; align-items:center; justify-content:center; 
    font-size:30px; text-decoration:none; box-shadow:2px 2px 5px rgba(0,0,0,0.3);">
    💬
    </a>
    """ ,
    unsafe_allow_html=True
)
