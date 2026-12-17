import streamlit as st

# 페이지 생성
main_page = st.Page("16_st_main.py", title="메인 페이지", icon="0️⃣")
widget_button = st.Page("16-2_st_widget_button.py", title="위젯 - 버튼", icon="1️⃣")
widget_input = st.Page("16-3_st_widget_input.py", title="위젯 - 입력", icon="2️⃣")
chat = st.Page("16-1_st_chat.py", title="채팅 요소", icon="3️⃣")

# 네비게이션 생성
pg = st.navigation([main_page, widget_button, widget_input,chat])

# Run
pg.run()