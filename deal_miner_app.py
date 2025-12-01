import streamlit as st
import time

# ==========================================
# 0. Configuration (Must be first)
# ==========================================
st.set_page_config(
    page_title="DealMiner AI", 
    page_icon="🤖", 
    layout="centered"
)

# ==========================================
# 1. Mock Agent Class
# ==========================================
class MockDealMinerAgent:
    def __init__(self):
        self.name = "DealMiner_v1"

    def run_step(self, query):
        q = query.lower()
        
        # Mock Logic based on keywords with EXPANDED data structure
        if "sony" in q:
            return {
                "score": 8.5, 
                "verdict_narrative": "Strong BUY recommendation. The 'Open-Box Excellent' condition offers a 20% discount versus retail, bringing it below the 12-month historical low for new units.",
                "best_deal": {
                    "price": 279.00,
                    "source": "Best Buy (Open-Box Excellent)",
                    "comparison": "Amazon: $348 | Walmart: $348 | Target: $349",
                    "history_12m": "Best Buy Low: $279 | Amazon Low: $298 | Walmart Low: $329"
                },
                "review_summary": "Top tech sites (RTings, TheVerge) rate this 9/10 for ANC performance. Users on Reddit consistently praise the noise cancellation but note the 'warm ears' issue after 2+ hours of use.",
                "alternatives": "Bose QuietComfort 45 ($229) for better comfort/folding design, or Sony ULT Wear ($199) if you prefer heavier bass."
            }
        elif "macbook" in q:
             return {
                "score": 6.0, 
                "verdict_narrative": "WAIT recommendation. The current price is standard MSRP. Historical data indicates a high likelihood of a $100 price drop during the upcoming holiday sales event.",
                "best_deal": {
                    "price": 999.00,
                    "source": "Apple Store / Amazon",
                    "comparison": "Amazon: $999 | Best Buy: $999 | B&H: $999",
                    "history_12m": "Amazon Low: $899 (Prime Day) | Best Buy Low: $899"
                },
                "review_summary": "The M3 chip is industry-leading for efficiency. However, The Verge and MKBHD criticize the 8GB RAM base model as insufficient for heavy multitasking in 2025.",
                "alternatives": "MacBook Air M2 (Refurbished) for $849 offers 90% of the performance for better value, or Dell XPS 13 for Windows users."
            }
        else:
            return {
                "score": 7.5, 
                "verdict_narrative": "BUY recommendation. A moderate discount is active. It is a safe purchase price, though not an all-time low.",
                "best_deal": {
                    "price": 150.00,
                    "source": "Amazon",
                    "comparison": "Amazon: $150 | Best Buy: $165",
                    "history_12m": "Amazon Low: $140 | Best Buy Low: $155"
                },
                "review_summary": "Generally positive reviews with 4.5/5 stars average across major platforms.",
                "alternatives": "Check previous generation models for deeper discounts."
            }

# ==========================================
# 2. State Initialization
# ==========================================
if 'agent' not in st.session_state:
    st.session_state.agent = MockDealMinerAgent()
if 'search_query' not in st.session_state:
    st.session_state.search_query = ""
if 'trigger_search' not in st.session_state:
    st.session_state.trigger_search = False

# Callback to handle Quick Chips
def set_search(term):
    st.session_state.search_query = term
    st.session_state.trigger_search = True

# ==========================================
# 3. Main UI Layout
# ==========================================
st.title("🤖 DealMiner AI")
st.markdown("### *Your Intelligent Electronics Shopping Assistant*")
st.markdown("---")

# Input Section
col1, col2 = st.columns([3, 1])
with col1:
    # Key="search_query" syncs this input with session_state
    query = st.text_input("Product Name", key="search_query", placeholder="e.g., Sony WH-1000XM5...")
with col2:
    st.write("") # Formatting spacer
    st.write("") 
    if st.button("🔍 Analyze", type="primary", use_container_width=True):
        st.session_state.trigger_search = True

# Quick Chips
st.caption("Try one of these:")
c1, c2, c3 = st.columns(3)
c1.button("🎧 Sony XM5", on_click=set_search, args=("Sony WH-1000XM5",), use_container_width=True)
c2.button("💻 MacBook Air", on_click=set_search, args=("MacBook Air M3",), use_container_width=True)
c3.button("📺 LG C3 OLED", on_click=set_search, args=("LG C3 OLED",), use_container_width=True)

# ==========================================
# 4. Execution Logic
# ==========================================
if st.session_state.trigger_search and query:
    # Reset trigger so we don't loop
    st.session_state.trigger_search = False
    
    # --- 1. Visual "Thinking" Process ---
    with st.status("🧠 **Agent is working...**", expanded=True) as status:
        st.write("🔍 Searching retailer APIs (Best Buy, Amazon, Walmart)...")
        time.sleep(0.8)
        st.write("📉 Fetching 12-month price history from CamelCamelCamel...")
        time.sleep(0.8)
        st.write("⭐ Summarizing reviews from Reddit and TechRadar...")
        time.sleep(0.8)
        st.write("🤖 Synthesizing final recommendation...")
        time.sleep(0.5)
        
        # Run the agent logic
        result = st.session_state.agent.run_step(query)
        
        status.update(label="Analysis Complete!", state="complete", expanded=False)
    
    st.divider()
    
    # --- 2. Reformatted Outputs by Rows ---

    # A. SCORE & NARRATIVE
    st.subheader("1. Score & Recommendation")
    row_a_1, row_a_2 = st.columns([1, 3])
    with row_a_1:
        st.metric("Deal Score", f"{result['score']}/10", delta=result['score']-5)
    with row_a_2:
        verdict_color = "green" if "BUY" in result['verdict_narrative'] else "orange"
        st.markdown(f":{verdict_color}[**{result['verdict_narrative']}**]")

    st.markdown("---")

    # B. BEST DEAL DETAILS
    st.subheader("2. Best Deal Analysis")
    with st.container(border=True):
        b1, b2 = st.columns(2)
        with b1:
            st.metric("Best Price Found", f"${result['best_deal']['price']}")
            st.caption(f"Source: {result['best_deal']['source']}")
        with b2:
            st.markdown("**Retailer Comparison:**")
            st.code(result['best_deal']['comparison'], language=None)
            st.markdown("**12-Month Low History:**")
            st.code(result['best_deal']['history_12m'], language=None)

    # C. REVIEWS
    st.subheader("3. Review Consensus")
    st.info(result['review_summary'], icon="📢")

    # D. OTHER CANDIDATES
    st.subheader("4. Alternative Candidates")
    st.warning(f"**Consider these options:** {result['alternatives']}", icon="💡")