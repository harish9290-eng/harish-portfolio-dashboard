import streamlit as st
import pandas as pd

st.set_page_config(page_title="Harish Portfolio Dashboard", layout="wide")

st.title("📊 Harish Portfolio Dashboard")

portfolio = pd.DataFrame({
    "Theme": [
        "Gold","Small Cap","Mid Cap","Core/Flexicap",
        "Financialization","Momentum","International",
        "Defence","Consumption","Manufacturing","Healthcare","Auto"
    ],
    "Portfolio %":[27,15,11,9,8,6,6,4,4,4,2,2]
})

sip = pd.DataFrame({
    "Theme":[
        "Small Cap","Financialization","Defence","Gold",
        "Auto","Mid Cap","Healthcare",
        "Manufacturing","Momentum","US Tech","Consumption"
    ],
    "SIP %":[19,17,10,8,8,7,6,6,4,3,3]
})

c1,c2 = st.columns(2)

with c1:
    st.subheader("Portfolio Allocation")
    st.dataframe(portfolio, use_container_width=True)
    st.bar_chart(portfolio.set_index("Theme"))

with c2:
    st.subheader("SIP Allocation")
    st.dataframe(sip, use_container_width=True)
    st.bar_chart(sip.set_index("Theme"))

st.subheader("Investment Committee")

st.success("Increase: PPFCF, Invesco Smallcap")
st.warning("Review: Defence, Healthcare")
st.info("Hold: Gold, Midcaps, Momentum")
