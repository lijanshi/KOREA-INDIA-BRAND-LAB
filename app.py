from pathlib import Path
import sys
import pandas as pd
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from analysis import load_trade_data, load_korea_exports

st.set_page_config(page_title="Korea–India Brand Intelligence Lab", page_icon="✦", layout="wide")
st.markdown("""
<style>
.stApp {
    background: #10131c !important;
    color: #f5f5f5 !important;
}

[data-testid="stSidebar"],
[data-testid="stSidebar"] > div,
[data-testid="stSidebarContent"] {
    background-color: #171c29 !important;
    color: #ffffff !important;
}

[data-testid="stSidebar"] * {
    color: #ffffff !important;
}

[data-testid="stHeader"] {
    background-color: #10131c !important;
}

[data-testid="stAppViewContainer"] {
    background-color: #10131c !important;
}
</style>
""", unsafe_allow_html=True)
st.markdown("""
<style>
.block-container {padding-top:2rem; max-width:1450px;}
[data-testid="stSidebar"] {background:#f6f4f0;}
.hero {padding:1.6rem 1.8rem;border-radius:18px;background:linear-gradient(120deg,#172b4d,#355c7d);color:white;margin-bottom:1rem;}
.hero h1 {color:white;font-size:2.25rem;margin-bottom:.35rem;}
.hero p {color:#e7edf5;margin-bottom:0;}
</style>
""", unsafe_allow_html=True)
st.sidebar.markdown("## ✦ K–I Brand Intelligence")
page = st.sidebar.radio("Navigate", ["Executive overview","Trade intelligence","Brand landscape","Data explorer","Methodology"])
st.sidebar.caption("Independent secondary-data project · v1.0 · 24 Dec 2026")
trade, exports = load_trade_data(), load_korea_exports()

if page == "Executive overview":
    st.markdown('<div class="hero"><h1>Korea–India Brand Intelligence Lab</h1><p>Understanding the Korean beauty industry across South Korea and India.</p></div>', unsafe_allow_html=True)
    st.write("A research-led analytics prototype combining trade statistics with a framework for brand, product, pricing and digital communication analysis.")
    latest = trade.sort_values("year").iloc[-1]
    c1,c2,c3 = st.columns(3)
    c1.metric("India imports from Korea · HS330499 · 2025", f"${latest.trade_value_usd_mn:.1f}M")
    c2.metric("South Korea cosmetics exports · 2025", "$11.4B")
    c3.metric("Markets covered", "India + South Korea")
    st.caption("HS330499 is a specific customs subheading, not the entire K-beauty market. National cosmetics exports have a broader scope.")
    a,b = st.columns(2)
    with a:
        st.subheader("Bilateral trade observations")
        fig = px.bar(trade, x="year", y="trade_value_usd_mn", color="reporter", barmode="group", labels={"trade_value_usd_mn":"USD million","year":"Year","reporter":"Reporter"})
        fig.update_layout(template="plotly_white", height=360)
        st.plotly_chart(fig, use_container_width=True)
    with b:
        st.subheader("South Korea cosmetics exports")
        fig = px.line(exports, x="year", y="exports_value", markers=True, labels={"exports_value":"USD billion","year":"Year"})
        fig.update_layout(template="plotly_white", height=360)
        st.plotly_chart(fig, use_container_width=True)
    st.warning("2024 bilateral observation is Korea-reported exports; other years are India-reported imports. Mirror statistics may differ, so do not calculate a continuous growth rate without harmonising reporter direction.")
    st.subheader("Research modules")
    cols = st.columns(4)
    for col,title,desc in zip(cols,["Trade intelligence","Brand landscape","Product & pricing","Digital communication"],["Bilateral trade flows","Verified brand presence","Comparable product observations","Public campaign coding"]):
        with col:
            st.markdown(f"**{title}**")
            st.caption(desc)

elif page == "Trade intelligence":
    st.title("Trade intelligence")
    st.write("HS330499: beauty/make-up/skin-care preparations, not elsewhere specified.")
    st.dataframe(trade[["year","reporter","partner","trade_flow","hs_code","trade_value_usd_mn","quantity_kg","source_url"]], use_container_width=True, hide_index=True)
    fig = px.bar(trade, x="year", y="trade_value_usd_mn", color="reporter", barmode="group", labels={"trade_value_usd_mn":"USD million"})
    fig.update_layout(template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("Each row links to its WITS / UN Comtrade source page.")

elif page == "Brand landscape":
    st.title("Brand landscape")
    st.write("Candidate Korean beauty brands for the sample. Market presence is not assumed and must be verified.")
    brands = pd.read_csv(ROOT/"data/raw/brand_candidates.csv")
    st.dataframe(brands, use_container_width=True, hide_index=True)
    presence = pd.read_csv(ROOT/"data/raw/brand_market_presence.csv")
    if presence.empty:
        st.info("No verified brand-market observations have been entered. Add documented evidence to data/raw/brand_market_presence.csv.")
    else:
        st.dataframe(presence, use_container_width=True, hide_index=True)

elif page == "Data explorer":
    st.title("Data explorer")
    files = {
        "Bilateral trade":ROOT/"data/processed/india_korea_hs330499_trade.csv",
        "South Korea exports":ROOT/"data/processed/south_korea_cosmetics_exports.csv",
        "Brand candidates":ROOT/"data/raw/brand_candidates.csv",
        "Product prices":ROOT/"data/raw/product_price_observations.csv",
        "Digital campaigns":ROOT/"data/raw/digital_campaign_observations.csv",
        "Consumer reviews":ROOT/"data/raw/consumer_review_sample.csv",
        "Source register":ROOT/"data/raw/source_register.csv"
    }
    choice = st.selectbox("Select a dataset", list(files))
    df = pd.read_csv(files[choice])
    st.caption(f"{len(df)} rows · {len(df.columns)} columns")
    st.dataframe(df, use_container_width=True, hide_index=True)
    st.download_button("Download CSV", df.to_csv(index=False).encode(), file_name=files[choice].name, mime="text/csv")

else:
    st.title("Research methodology")
    st.markdown("""
**Design:** comparative, exploratory secondary-data study.  
**Geography:** South Korea and India.  
**Target period:** 2020–2025 where comparable data exist.  
**Initial product focus:** skincare; expand only where comparable evidence exists.

### Data sources
- World Bank WITS / UN Comtrade for merchandise trade.
- South Korea Ministry of Food and Drug Safety (MFDS), via Korea.net, for national cosmetics export context.
- Official brand websites and authorised retailers for brand/product observations.
- Public brand-owned social channels for campaign observations.
- Public review pages for exploratory review analysis, where platform terms permit.

### Data integrity rules
1. Record HS classification and reporter/partner direction.
2. Do not mix HS3304, HS330499 and national cosmetics totals.
3. Record currency, pack size, seller, date and promotion status for prices.
4. Social metrics are not proof of sales or campaign effectiveness.
5. Reviews are self-selected, non-representative samples.
6. Keep raw data unchanged; document transformations.
7. Missing values remain blank, never zero.

### Current limitations
The repository contains a small source-linked trade sample and national export context. Brand-market, product-price, campaign and review templates are empty pending verified collection. This is a working prototype, not a complete market census.
""")
