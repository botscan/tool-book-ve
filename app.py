import streamlit as st
import unicodedata

st.set_page_config(page_title="Tool Quét Hộ Chiếu Ra Lệnh GDS", page_icon="✈️", layout="centered")

st.title("✈️ Tool Trích Xuất Hộ Chiếu & CCCD ra Lệnh Amadeus (1A)")
st.write("Điền nhanh thông tin hộ chiếu để tạo lệnh `SRDOCS` chuẩn 100%.")

uploaded_file = st.file_uploader("Tải ảnh hộ chiếu/CCCD lên để đối chiếu", type=["jpg", "jpeg", "png"])
if uploaded_file is not None:
    st.image(uploaded_file, caption="Ảnh hộ chiếu khách gửi", use_container_width=True)

st.subheader("📝 Nhập thông tin nhanh:")
col1, col2 = st.columns(2)
with col1:
    p_num = st.text_input("Số hộ chiếu / Số giấy tờ:", "EK8291150")
    nat = st.text_input("Quốc tịch (3 chữ cái):", "CHN")
with col2:
    dob = st.text_input("Ngày sinh (VD: 14JUL73):", "14JUL73")
    sex = st.selectbox("Giới tính:", ["F", "M"])

full_name = st.text_input("Họ và Tên (Định dạng HỌ/TEN):", "WANG/FENGNIAN")
exp_date = st.text_input("Ngày hết hạn hộ chiếu (VD: 12JUL33):", "12JUL33")

if st.button("🚀 TẠO LỆNH GDS AMADEUS"):
    cmd = f"SRDOCSYYHK1-I-{nat.upper()}-{p_num.upper()}-{nat.upper()}-{dob.upper()}-{sex.upper()}-{exp_date.upper()}-{full_name.upper()}"
    st.markdown("### 👉 Dọn xong lệnh, copy dùng ngay:")
    st.code(cmd, language="text")
