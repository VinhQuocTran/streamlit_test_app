import streamlit as st


st.header("ABC")

svg_code="""
<svg width="200" height="50">
    <path d="M0,0 h180 l20,25.0 l-20,25.0 h-180 z" fill="#7dadf9" />
    <text x="90.0" y="25.0" dominant-baseline="middle" text-anchor="middle" fill="white" font-size="14" font-weight="bold" font-family="Arial, sans-serif">
        Pick Subcategory
    </text>
</svg>
"""

st.markdown(svg_code,unsafe_allow_html=True)