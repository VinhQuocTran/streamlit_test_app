import streamlit as st



page1 = st.Page("pages/config/page1.py", title="AAAA",icon=":material/build:")
page2 = st.Page("pages/monitor/page2.py", title="BBBB")


pg = st.navigation(
    {
        "Config 🛠️": [page1],
        "Monitor 🔎": [page2],
    }
)

pg.run()