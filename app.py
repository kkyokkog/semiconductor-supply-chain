import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="공급망 위험 분석", layout="wide")

st.title("반도체 공급망 위험 분석")
st.write("국가별 수입 의존도와 공급 차질 영향을 분석합니다.")

# 국가별 실제 수입 비중
data = {
    "국가": ["중국", "일본", "싱가포르", "체코", "미국"],
    "수입 비중": [33.79, 29.40, 12.81, 10.42, 7.40]
}

df = pd.DataFrame(data)

st.subheader("1. 국가별 수입 비중")
st.bar_chart(df.set_index("국가"))

st.subheader("2. 공급 차질 시뮬레이션")

target = st.selectbox("공급 차질 국가", df["국가"])
rate = st.slider("공급 감소율 (%)", 0, 100, 30)

share = df.loc[df["국가"] == target, "수입 비중"].iloc[0]
reduction = share * rate / 100

st.metric("전체 공급 감소율", f"{reduction:.2f}%")

st.subheader("3. 수입처 다변화")

diversify = st.slider("중국 수입 비중 감소량 (%p)", 0, 20, 15)

original = 33.79 * 0.30
new = (33.79 - diversify) * 0.30

result = pd.DataFrame({
    "구분": ["기존", "다변화 이후"],
    "공급 감소율": [original, new]
})

st.bar_chart(result.set_index("구분"))

st.metric("공급 감소율 개선", f"{original-new:.2f}%p")
