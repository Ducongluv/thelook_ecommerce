import streamlit as st
from datetime import date
import json
from google.cloud import bigquery
from google.oauth2 import service_account

st.title('theLook eCommere 분석 보고서')
st.caption('BigQuery 샘플 데이터를 활용하 분석 포트폴리오 예시')

# 사이드바 항목
st.sidebar.header('보고서 메뉴')

# 사이드바에 셀렉트박스 추가
page = st.sidebar.selectbox(
    '분석 페이지 선택',
    ['종합 요약', '매출분석', '상품분석', '고객 분석', '구매 분석', '주문/배송 분석']
)

today = date.today()
start_date = st.sidebar.date_input(
    '시작일',
    value = date(today.year, 1, 1)
)

end_date = st.sidebar.date_input(
    '종료일',
    value = today
)

st.header(page)
st.write(start_date)
st.write(end_date)