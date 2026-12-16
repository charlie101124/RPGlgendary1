import random
import streamlit as st

st.set_page_config(page_title="해커의 은신처 | 단어 해독", page_icon="🔐", layout="centered")

# 문제 데이터: 정답, 설명, 힌트
QUESTIONS = [
    {
        "word": "FIREWALL",
        "meaning": "외부의 허가되지 않은 접근을 차단하는 보안 시스템",
        "hint": "컴퓨터 네트워크의 출입문을 지키는 벽",
    },
    {
        "word": "PASSWORD",
        "meaning": "사용자가 본인임을 확인하기 위해 입력하는 비밀 문자열",
        "hint": "계정에 로그인할 때 입력하는 것",
    },
    {
        "word": "PHISHING",
        "meaning": "가짜 사이트나 메시지로 개인정보를 속여 빼내는 공격",
        "hint": "물고기를 낚는 것처럼 사람을 속이는 수법",
    },
    {
        "word": "ENCRYPTION",
        "meaning": "정보를 알아볼 수 없는 형태로 바꾸어 보호하는 기술",
        "hint": "정보를 암호문으로 바꾸는 과정",
    },
    {
        "word": "MALWARE",
        "meaning": "컴퓨터나 네트워크에 피해를 주도록 만들어진 악성 프로그램",
        "hint": "바이러스, 랜섬웨어 등이 포함되는 넓은 개념",
    },
    {
        "word": "BACKUP",
        "meaning": "데이터가 사라지거나 손상될 상황에 대비해 복사본을 보관하는 것",
        "hint": "중요한 파일의 예비 사본",
    },
    {
        "word": "ROUTER",
        "meaning": "서로 다른 네트워크 사이에서 데이터가 이동할 경로를 정하는 장치",
        "hint": "인터넷 연결에 자주 사용하는 네트워크 장비",
    },
    {
        "word": "COOKIE",
        "meaning": "웹사이트가 브라우저에 저장하는 작은 데이터",
        "hint": "웹사이트의 로그인 상태나 설정을 기억하는 데 쓰임",
    },
]

TOTAL_ROUNDS = 5


def start_game():
    questions = random.sample(QUESTIONS, k=TOTAL_ROUNDS)
    st.session_state.questions = questions
    st.session_state.round = 0
    st.session_state.score = 0
    st.session_state.finished = False
    st.session_state.answered = False
    st.session_state.feedback = ""
    st.session_state.hint_used = False


if "questions" not in st.session_state:
    start_game()

st.title("🔐 해커의 은신처")
st.subheader("단어 해독 미션")
st.write("설명을 읽고 숨겨진 보안 단어를 맞혀 보세요. 총 5문제입니다.")

# 점수 및 진행 상황
st.progress(min(st.session_state.round / TOTAL_ROUNDS, 1.0))
st.caption(f"진행 상황: {min(st.session_state.round + 1, TOTAL_ROUNDS)} / {TOTAL_ROUNDS}  |  점수: {st.session_state.score}점")

if not st.session_state.finished:
    question = st.session_state.questions[st.session_state.round]

    st.markdown("### 📡 해독할 설명")
    st.info(question["meaning"])
    st.markdown(f"**글자 수:** {len(question['word'])}개")

    # 힌트는 사용해도 정답 점수에 영향 없음
    if st.button("💡 힌트 보기", disabled=st.session_state.hint_used or st.session_state.answered):
        st.session_state.hint_used = True
        st.rerun()

    if st.session_state.hint_used:
        st.warning(f"힌트: {question['hint']}")

    with st.form(key=f"answer_form_{st.session_state.round}"):
        answer = st.text_input("정답을 영어로 입력하세요", placeholder="예: FIREWALL").strip().upper()
        submitted = st.form_submit_button("정답 제출", use_container_width=True)

    if submitted and not st.session_state.answered:
        if answer == question["word"]:
            st.session_state.score += 20
            st.session_state.feedback = f"정답입니다! +20점  정답: {question['word']}"
        else:
            st.session_state.feedback = f"아쉽습니다. 정답은 {question['word']}입니다."
        st.session_state.answered = True
        st.rerun()

    if st.session_state.answered:
        if st.session_state.feedback.startswith("정답입니다"):
            st.success(st.session_state.feedback)
        else:
            st.error(st.session_state.feedback)

        if st.button("다음 문제", type="primary", use_container_width=True):
            st.session_state.round += 1
            st.session_state.answered = False
            st.session_state.feedback = ""
            st.session_state.hint_used = False
            if st.session_state.round >= TOTAL_ROUNDS:
                st.session_state.finished = True
            st.rerun()

else:
    st.balloons()
    st.title("미션 완료!")
    st.metric("최종 점수", f"{st.session_state.score} / 100점")

    if st.session_state.score == 100:
        st.success("완벽한 해독입니다. 당신은 보안 전문가!")
    elif st.session_state.score >= 60:
        st.success("훌륭합니다! 보안 지식이 꽤 있군요.")
    else:
        st.info("좋은 도전이었습니다. 다시 도전해서 최고 점수에 도달해 보세요.")

    if st.button("🔄 다시 도전하기", type="primary", use_container_width=True):
        start_game()
        st.rerun()

st.divider()
st.caption("해커의 은신처 | 단어 해독 미션")
