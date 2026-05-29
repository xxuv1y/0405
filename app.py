import streamlit as st

st.set_page_config(
    page_title="연애 코칭 앱",
    page_icon="💌",
    layout="centered"
)

st.title("💌 연애 코칭 앱")
st.write("연애 고민을 입력하면 간단한 조언을 해드립니다.")

user_input = st.text_area(
    "고민 입력",
    placeholder="예: 썸 타는 사람이 연락이 뜸해졌어요..."
)

def love_coach(text):
    text = text.lower()

    if "연락" in text:
        return "상대의 템포를 존중하면서 너무 조급하게 몰아붙이지 않는 게 좋아요."

    elif "고백" in text:
        return "완벽한 타이밍보다 자연스럽고 솔직한 표현이 더 중요해요."

    elif "이별" in text:
        return "지금은 감정을 억누르기보다 충분히 정리할 시간을 가지는 게 좋아요."

    elif "썸" in text:
        return "가벼운 관심 표현과 꾸준한 대화가 관계를 자연스럽게 발전시켜줘요."

    elif "데이트" in text:
        return "상대가 편안함을 느낄 수 있는 분위기를 만드는 게 가장 중요해요."

    else:
        return "상대방의 감정을 존중하면서 솔직하게 대화해보세요."

if st.button("조언 받기"):
    if user_input.strip() == "":
        st.warning("고민을 입력해주세요.")
    else:
        answer = love_coach(user_input)
        st.success(answer)
