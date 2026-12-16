import random
import streamlit as st

st.set_page_config(
    page_title="우리말 초성 퀴즈",
    page_icon="🧩",
    layout="centered",
)

# 초성, 정답, 설명, 힌트
WORD_BANK = [
    {"초성": "ㅂㄴㄴ", "정답": "바나나", "설명": "길쭉하고 노란색이며 껍질을 벗겨 먹는 과일", "힌트": "원숭이가 좋아하는 과일로 자주 등장해요."},
    {"초성": "ㄱㅇ", "정답": "거울", "설명": "자신의 모습을 비춰 볼 수 있는 물건", "힌트": "외출하기 전에 얼굴이나 옷차림을 확인할 때 사용해요."},
    {"초성": "ㅅㅈㄱ", "정답": "사진기", "설명": "사진을 찍는 데 사용하는 기계", "힌트": "카메라라고도 불러요."},
    {"초성": "ㅂㅅ", "정답": "분수", "설명": "전체를 똑같이 나눈 것 중 일부를 나타내는 수", "힌트": "1/2, 3/4와 같은 형태로 표현해요."},
    {"초성": "ㅈㅈㄱ", "정답": "자전거", "설명": "페달을 밟아 두 바퀴로 움직이는 탈것", "힌트": "헬멧을 쓰고 타면 더 안전해요."},
    {"초성": "ㄷㅅㄱ", "정답": "도서관", "설명": "책을 읽거나 빌릴 수 있는 장소", "힌트": "조용히 해야 하는 공공장소예요."},
    {"초성": "ㅇㅅㄱ", "정답": "우산", "설명": "비나 햇빛을 피하기 위해 펼쳐 쓰는 물건", "힌트": "비 오는 날 자주 챙겨요."},
    {"초성": "ㅊㅅ", "정답": "청소", "설명": "먼지나 더러운 것을 치워 깨끗하게 만드는 일", "힌트": "빗자루나 걸레를 사용할 수 있어요."},
    {"초성": "ㅂㅅㄱ", "정답": "보석", "설명": "아름답고 희귀하여 장신구 등에 쓰이는 귀한 돌", "힌트": "다이아몬드가 대표적인 예예요."},
    {"초성": "ㅍㄷ", "정답": "파도", "설명": "바람 등의 영향으로 바다나 호수의 물이 일렁이는 현상", "힌트": "바닷가에서 밀려왔다가 물러가요."},
    {"초성": "ㄱㅂ", "정답": "가방", "설명": "물건을 넣어 들고 다니는 도구", "힌트": "학생들이 책과 필통을 넣어 다녀요."},
    {"초성": "ㅅㄹ", "정답": "사람", "설명": "생각하고 말하며 사회를 이루어 살아가는 존재", "힌트": "이 퀴즈를 풀고 있는 존재이기도 해요."},
    {"초성": "ㅂㄷ", "정답": "바다", "설명": "넓고 짠물이 모여 있는 곳", "힌트": "물고기와 고래가 살아가는 곳이에요."},
    {"초성": "ㅈㅇ", "정답": "종이", "설명": "글씨를 쓰거나 그림을 그리는 데 사용하는 얇은 재료", "힌트": "공책이나 책을 만드는 데 쓰여요."},
    {"초성": "ㅎㄱ", "정답": "학교", "설명": "학생들이 모여 공부하고 생활하는 교육 기관", "힌트": "수업과 쉬는 시간이 있어요."},
]

ROUNDS = 5


def new_game():
    st.session_state.questions = random.sample(WORD_BANK, ROUNDS)
    st.session_state.current = 0
    st.session_state.score = 0
    st.session_state.answered = False
    st.session_state.feedback = ""
    st.session_state.hint_open = False
    st.session_state.finished = False


if "questions" not in st.session_state:
    new_game()

st.title("🧩 우리말 초성 퀴즈")
st.write("초성을 보고 알맞은 단어를 맞혀 보세요!")
st.caption("총 5문제 · 정답 한 개당 20점")

if not st.session_state.finished:
    number = st.session_state.current
    question = st.session_state.questions[number]

    st.progress(number / ROUNDS)
    st.markdown(f"### 문제 {number + 1} / {ROUNDS}")

    st.markdown(
        f"""
        <div style="
            background-color: #eef3ff;
            color: #172554;
            border-radius: 14px;
            padding: 24px;
            text-align: center;
            margin: 12px 0;
        ">
            <div style="font-size: 16px;">초성을 맞혀 보세요</div>
            <div style="font-size: 42px; font-weight: 800; letter-spacing: 8px;">
                {question["초성"]}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.info(f"뜻: {question['설명']}")

    if not st.session_state.answered:
        if st.button("💡 힌트 보기", disabled=st.session_state.hint_open):
            st.session_state.hint_open = True
            st.rerun()

        if st.session_state.hint_open:
            st.warning(f"힌트: {question['힌트']}")

        with st.form(key=f"answer_{number}"):
            answer = st.text_input("정답 입력", placeholder="여기에 단어를 입력하세요")
            submitted = st.form_submit_button("정답 확인", use_container_width=True)

        if submitted:
            cleaned = answer.strip().replace(" ", "")
            if cleaned == question["정답"]:
                st.session_state.score += 20
                st.session_state.feedback = f"정답입니다! +20점 · 정답: {question['정답']}"
            else:
                st.session_state.feedback = f"아쉽습니다. 정답은 '{question['정답']}'입니다."
            st.session_state.answered = True
            st.rerun()

    if st.session_state.answered:
        if st.session_state.feedback.startswith("정답입니다"):
            st.success(st.session_state.feedback)
        else:
            st.error(st.session_state.feedback)

        if st.button("다음 문제", type="primary", use_container_width=True):
            st.session_state.current += 1
            st.session_state.answered = False
            st.session_state.feedback = ""
            st.session_state.hint_open = False
            if st.session_state.current >= ROUNDS:
                st.session_state.finished = True
            st.rerun()

else:
    st.progress(1.0)
    st.balloons()
    st.title("🎉 퀴즈 완료!")
    st.metric("최종 점수", f"{st.session_state.score} / 100점")

    if st.session_state.score == 100:
        st.success("완벽합니다! 초성 퀴즈를 모두 맞혔어요.")
    elif st.session_state.score >= 60:
        st.success("잘했어요! 우리말 실력이 훌륭하네요.")
    else:
        st.info("다시 도전해 보세요. 다음에는 더 높은 점수를 받을 수 있을 거예요.")

    if st.button("🔄 다시 시작하기", type="primary", use_container_width=True):
        new_game()
        st.rerun()

st.divider()
st.caption("우리말 초성 퀴즈 | Streamlit으로 제작")
