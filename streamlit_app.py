import streamlit as st

# 1. 자료형 및 세션 상태 초기화 (데이터 유지용)
menus = ["Americano", "카페라떼", "딸기스무디", "초코프라페"]
prices = [3000, 3500, 4500, 5000]

if 'order_list' not in st.session_state:
    st.session_state.order_list = []
if 'total_price' not in st.session_state:
    st.session_state.total_price = 0

st.title("☕ AI 카페 키오스크")

# 2. 메뉴판 출력 (화면 구성)
st.subheader("--- 메뉴판 ---")
cols = st.columns(len(menus))
for i in range(len(menus)):
    with cols[i]:
        st.write(f"**{menus[i]}**")
        st.write(f"{prices[i]}원")
        # 3. 조건문 및 버튼 활용 (주문 수집)
        if st.button(f"{menus[i]} 담기", key=f"btn_{i}"):
            st.session_state.order_list.append(menus[i])
            st.session_state.total_price += prices[i]
            st.toast(f"'{menus[i]}'가 장바구니에 담겼습니다!")

st.divider()

# 4. 장바구니 및 결제 처리
st.subheader("🛒 장바구니")
if st.session_state.order_list:
    for item in st.session_state.order_list:
        st.write(f"- {item}")
    st.write(f"**총 결제 금액: {st.session_state.total_price}원**")
    
    # 돈 입력받기
    my_money = st.number_input("가진 돈을 입력해주세요:", min_value=0, step=100)

    if st.button("결제하기"):
        if my_money >= st.session_state.total_price:
            st.success(f"결제가 완료되었습니다! 거스름돈: {my_money - st.session_state.total_price}원")
            # 초기화 버튼 기능
            st.session_state.order_list = []
            st.session_state.total_price = 0
        else:
            st.error(f"결제 실패: 잔액이 {st.session_state.total_price - my_money}원 부족합니다.")
else:
    st.info("장바구니가 비어 있습니다.")

# 장바구니 비우기 버튼
if st.button("장바구니 비우기"):
    st.session_state.order_list = []
    st.session_state.total_price = 0
    st.rerun()