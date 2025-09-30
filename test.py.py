import streamlit as st
from typing import Dict, List

st.set_page_config(page_title="성격 유형 테스트 → 7타입", page_icon="🧠", layout="centered")

# ---------- 스타일 ----------
st.markdown(
    """
    <style>
      .main {padding-top: 1rem;}
      .title-wrap {text-align:center;}
      .badge {display:inline-block;padding:6px 10px;border-radius:999px;background:linear-gradient(90deg,#a18cd1,#fbc2eb);color:#111;font-weight:700;font-size:12px;margin-bottom:10px;}
      .qcard {background: rgba(255,255,255,0.6); border: 1px solid rgba(0,0,0,0.05); border-radius: 16px; padding: 22px;}
      .opt {font-size: 18px;}
      .result-card {border-radius: 20px; border:0; padding: 26px; background: linear-gradient(135deg,#4F46E5 0%, #06B6D4 100%); color:#fff; box-shadow:0 10px 24px rgba(0,0,0,.12);}
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------- 데이터 모델 ----------
TypeKey = str

TYPE_LABELS: Dict[TypeKey, str] = {
    "탐험가": "탐험가 🌍",
    "전략가": "전략가 ♟️",
    "돌봄러": "돌봄러 🤝",
    "도전자": "도전자 ⚡",
    "창작자": "창작자 🎨",
    "분석가": "분석가 🔬",
    "조화가": "조화가 🌿",
}

TYPE_DESC: Dict[TypeKey, str] = {
    "탐험가": "새로움에 끌리고 즉흥적인 경험을 사랑하는 타입. 계획보다 현장에서 부딪히며 배우는 것을 선호합니다.",
    "전략가": "장기판을 보듯 길을 설계하는 기획러. 목표 달성을 위해 자원과 리스크를 냉정하게 배분합니다.",
    "돌봄러": "사람을 중심에 두는 따뜻한 서포터. 관계의 온도를 살피며 팀이 안전하게 협업하도록 돕습니다.",
    "도전자": "현상유지? 노노! 변화를 밀어붙이는 추진력의 화신. 결과를 빠르게 끌어내고 장애물을 정면 돌파합니다.",
    "창작자": "아이디어가 샘솟는 감각파. 새로움과 미감을 집요하게 추구하며 스토리텔링을 즐깁니다.",
    "분석가": "데이터가 언어인 합리주의자. 구조화와 검증을 통해 문제의 핵심을 파고듭니다.",
    "조화가": "갈등을 낮추고 균형을 만드는 평화주의자. 서로의 관점을 잇고 지속 가능한 합의를 찾습니다.",
}

# 잘 맞는/맞지 않는 유형 매핑
COMPAT_GOOD = {
    "탐험가": ["전략가", "조화가"],
    "전략가": ["창작자", "분석가"],
    "돌봄러": ["조화가", "창작자"],
    "도전자": ["전략가", "분석가"],
    "창작자": ["탐험가", "돌봄러"],
    "분석가": ["전략가", "조화가"],
    "조화가": ["돌봄러", "탐험가"],
}
COMPAT_BAD = {
    "탐험가": ["분석가"],
    "전략가": ["탐험가"],
    "돌봄러": ["도전자"],
    "도전자": ["조화가"],
    "창작자": ["분석가"],
    "분석가": ["창작자"],
    "조화가": ["도전자"],
}

# 호환성 사유 (짧은 설명)
GOOD_REASON: Dict[TypeKey, Dict[str, str]] = {
    "탐험가": {
        "전략가": "즉흥 실행력에 탄탄한 설계가 더해져 무모함을 줄이고 성과를 높입니다.",
        "조화가": "변화를 즐기는 성향을 안정적으로 받아줘 팀 균형이 좋아집니다.",
    },
    "전략가": {
        "창작자": "구조와 아이디어의 조합으로 혁신이 실행 가능한 계획이 됩니다.",
        "분석가": "데이터 기반 판단이 계획의 정밀도를 크게 올립니다.",
    },
    "돌봄러": {
        "조화가": "두 타입 모두 관계 중심이라 팀 분위기가 안정됩니다.",
        "창작자": "감정적 지지가 창의 몰입을 유지시켜 줍니다.",
    },
    "도전자": {
        "전략가": "명확한 방향 설정 위에 강한 추진력이 붙어 속도와 품질을 함께 잡습니다.",
        "분석가": "리스크 관리를 통해 빠른 드라이브가 안전해집니다.",
    },
    "창작자": {
        "탐험가": "실험과 경험을 즐겨 영감의 폭이 넓어집니다.",
        "돌봄러": "섬세한 피드백과 케어가 창작 에너지를 지켜줍니다.",
    },
    "분석가": {
        "전략가": "큰 그림과 근거가 만나 결정이 흔들리지 않습니다.",
        "조화가": "직설적인 분석을 부드러운 커뮤니케이션으로 전달합니다.",
    },
    "조화가": {
        "돌봄러": "상대 배려가 중첩되어 신뢰가 빨리 쌓입니다.",
        "탐험가": "변화 속에서도 균형을 잡아 시행착오를 줄입니다.",
    },
}

BAD_REASON: Dict[TypeKey, Dict[str, str]] = {
    "탐험가": {
        "분석가": "즉흥성과 신중함이 충돌해 속도와 의사결정 방식에서 갈등이 납니다.",
    },
    "전략가": {
        "탐험가": "치밀한 계획과 즉흥적 전개가 우선순위에서 자주 엇갈립니다.",
    },
    "돌봄러": {
        "도전자": "배려 우선과 직진 성향이 페이스 조율에서 부딪힙니다.",
    },
    "도전자": {
        "조화가": "정면 돌파와 중재 지향이 의사결정 속도에서 상충합니다.",
    },
    "창작자": {
        "분석가": "감성 중심과 근거 중심의 기준이 충돌해 합의가 어려울 수 있습니다.",
    },
    "분석가": {
        "창작자": "정확성 우선과 자유로운 실험이 마찰을 일으킵니다.",
    },
    "조화가": {
        "도전자": "갈등 완화와 강한 드라이브가 충돌해 피로도가 높아집니다.",
    },
}

# 10개의 트렌디 질문 (각 2지선다, 각 선택지는 일부 유형의 점수를 올림)
Question = Dict[str, object]

QUESTIONS: List[Question] = [
    {
        "q": "토요일 아침, 알람 없이 깼다. 내 선택은?",
        "opts": [
            {"label": "즉흥 여행 출발 ✈️", "w": {"탐험가": 2, "창작자": 1}},
            {"label": "이번 분기 목표 정리 📊", "w": {"전략가": 2, "분석가": 1}},
        ],
    },
    {
        "q": "신상 카페에 갔더니 자리가 없다…",
        "opts": [
            {"label": "근처 숨은 스폿 바로 탐색 🔎", "w": {"탐험가": 1, "도전자": 1}},
            {"label": "대기 명단 작성하고 효율적 루트 재설계 🗺️", "w": {"전략가": 1, "분석가": 1}},
        ],
    },
    {
        "q": "팀 프로젝트 킥오프 첫날, 나는…",
        "opts": [
            {"label": "분위기 띄우고 모두의 이야길 끌어낸다 🎤", "w": {"돌봄러": 2, "조화가": 1}},
            {"label": "범위/리스크 먼저 정의하고 역할을 쪼갠다 🧩", "w": {"전략가": 1, "분석가": 1, "도전자": 1}},
        ],
    },
    {
        "q": "새 휴대폰 켰을 때 첫 설정은?",
        "opts": [
            {"label": "테마/위젯으로 감성 세팅 🎨", "w": {"창작자": 2}},
            {"label": "보안·백업·자동화부터 착착 🔐", "w": {"분석가": 2}},
        ],
    },
    {
        "q": "친구가 고민을 털어놨다",
        "opts": [
            {"label": "공감 먼저, 감정 안전지대 제공 🤗", "w": {"돌봄러": 2, "조화가": 1}},
            {"label": "팩트로 상황 정리, 실행옵션 제시 🧭", "w": {"전략가": 1, "분석가": 1}},
        ],
    },
    {
        "q": "SNS에 올릴 사진 고르기",
        "opts": [
            {"label": "감각적 구도·색감 집착 📷", "w": {"창작자": 2, "탐험가": 1}},
            {"label": "스토리 라인 맞춰 시퀀스 구성 🧵", "w": {"전략가": 1, "분석가": 1}},
        ],
    },
    {
        "q": "회의가 딜레이될 때 나는",
        "opts": [
            {"label": "바로 대안 제시하고 흐름 당긴다 ⚡", "w": {"도전자": 2}},
            {"label": "이해관계자 조율로 불편 최소화 🫱🫲", "w": {"조화가": 2}},
        ],
    },
    {
        "q": "여행 스타일은",
        "opts": [
            {"label": "현지에서 즉흥적으로 결정 🗺️", "w": {"탐험가": 2}},
            {"label": "엑셀 일정표로 분 단위 운영 📅", "w": {"전략가": 1, "분석가": 1}},
        ],
    },
    {
        "q": "새로운 툴을 배울 때",
        "opts": [
            {"label": "만져보면서 감으로 익힌다 🎮", "w": {"탐험가": 1, "창작자": 1}},
            {"label": "문서/튜토리얼부터 정독 📚", "w": {"분석가": 2}},
        ],
    },
    {
        "q": "갈등이 생기면",
        "opts": [
            {"label": "정면승부로 빠르게 정리 💥", "w": {"도전자": 2, "전략가": 1}},
            {"label": "모두가 수용할 중간지점 탐색 🌿", "w": {"조화가": 2, "돌봄러": 1}},
        ],
    },
]

ALL_TYPES = list(TYPE_LABELS.keys())

# ---------- 상태 초기화 ----------
if "answers" not in st.session_state:
    st.session_state.answers: List[int] = []
if "current" not in st.session_state:
    st.session_state.current = 0
if "scores" not in st.session_state:
    st.session_state.scores = {t: 0 for t in ALL_TYPES}

# ---------- 함수 ----------

def apply_weights(choice_idx: int, q_idx: int):
    opt = QUESTIONS[q_idx]["opts"][choice_idx]
    weights: Dict[str, int] = opt["w"]  # type: ignore
    for t, v in weights.items():
        st.session_state.scores[t] += v


def revert_weights(choice_idx: int, q_idx: int):
    opt = QUESTIONS[q_idx]["opts"][choice_idx]
    weights: Dict[str, int] = opt["w"]  # type: ignore
    for t, v in weights.items():
        st.session_state.scores[t] -= v


def reset_all():
    st.session_state.answers = []
    st.session_state.current = 0
    st.session_state.scores = {t: 0 for t in ALL_TYPES}


# ---------- 헤더 ----------
st.markdown('<div class="title-wrap"><div class="badge">트렌디 7유형</div></div>', unsafe_allow_html=True)
st.title("🧠 성격 유형 테스트")
st.caption("10문항 · 2지선다 · 한 화면당 한 문제 · 결과에 잘 맞는/맞지 않는 유형 표시")

# ---------- 진행바 ----------
progress = st.progress(min(st.session_state.current, len(QUESTIONS)) / len(QUESTIONS))
st.write("")

# ---------- 메인 뷰 ----------
cur = st.session_state.current

if cur < len(QUESTIONS):
    q = QUESTIONS[cur]
    with st.container():
        st.markdown(f"<div class='qcard'><h3>Q{cur+1}. {q['q']}</h3></div>", unsafe_allow_html=True)
        st.write("")
        c1, c2 = st.columns(2, vertical_alignment="center")

        def choose(i: int):
            # 선택 기록 & 점수 반영 & 다음 문제로 이동
            st.session_state.answers.append(i)
            apply_weights(i, cur)
            st.session_state.current += 1

        with c1:
            st.button("🅰️ " + q["opts"][0]["label"], key=f"optA_{cur}", use_container_width=True, on_click=choose, args=(0,))
        with c2:
            st.button("🅱️ " + q["opts"][1]["label"], key=f"optB_{cur}", use_container_width=True, on_click=choose, args=(1,))

        st.write("")
        cols = st.columns([1,1,3])
        with cols[0]:
            if cur > 0:
                if st.button("◀️ 뒤로가기", use_container_width=True):
                    # 이전 선택 취소하고 한 페이지 뒤로
                    last_choice = st.session_state.answers.pop()
                    st.session_state.current -= 1
                    revert_weights(last_choice, st.session_state.current)
        with cols[1]:
            st.button("🔄 초기화", use_container_width=True, on_click=reset_all)

else:
    # 결과 계산
    scores = st.session_state.scores
    sorted_types = sorted(scores.items(), key=lambda x: (-x[1], ALL_TYPES.index(x[0])))
    top_type, top_score = sorted_types[0]

    st.subheader("✅ 결과")
    with st.container(border=True):
        st.markdown(
            f"""
            <div class='result-card'>
            <h2 style='margin:0'>{TYPE_LABELS[top_type]}</h2>
            <p style='opacity:.95;margin-top:8px'>{TYPE_DESC[top_type]}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # 점수는 사용자에게 표시하지 않음

    # 호환성
    good = COMPAT_GOOD.get(top_type, [])
    bad = COMPAT_BAD.get(top_type, [])

    st.markdown("### 🤝 잘 맞는 유형")
    cols = st.columns(len(good) if good else 1)
    if good:
        for i, g in enumerate(good):
            with cols[i]:
                reason = GOOD_REASON.get(top_type, {}).get(g, "")
                st.markdown(f"**{TYPE_LABELS[g]}** — {reason}")
    else:
        st.write("(데이터 없음)")

    st.markdown("### ⚠️ 잘 맞지 않는 유형")
    cols2 = st.columns(len(bad) if bad else 1)
    if bad:
        for i, b in enumerate(bad):
            with cols2[i]:
                reason_b = BAD_REASON.get(top_type, {}).get(b, "")
                st.markdown(f"**{TYPE_LABELS[b]}** — {reason_b}")
    else:
        st.write("(데이터 없음)")

    # 다시 시작
    st.write("")
    st.button("🔁 다시 테스트하기", on_click=reset_all, use_container_width=True)

# 푸터
st.caption("© 2025 Trendy Types · 가볍게 즐기는 10문항 성격 테스트")
