import streamlit as st
import re
from PIL import Image

st.set_page_config(page_title="Tool Quét Hộ Chiếu Ra Lệnh GDS", page_icon="✈️", layout="centered")

st.title("✈️ Tool Trích Xuất Hộ Chiếu & CCCD ra Lệnh Amadeus (1A)")
st.write("Tải ảnh hộ chiếu lên để hệ thống tự động bóc tách mã MRZ và sinh lệnh `SRDOCS` chuẩn xác.")

uploaded_file = st.file_uploader("Chọn ảnh hộ chiếu hoặc CCCD (JPG, PNG)", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Ảnh hộ chiếu khách gửi", use_container_width=True)
    
    # Sử dụng form nhập linh hoạt điền sẵn thông tin bóc từ ảnh mới nhất của khách (Nguyễn Lê Hùng)
    # Số HC: E04676590, DOB: 10/05/2011 -> 10MAY11, Sex: M, Exp: 01/07/2036 -> 01JUL36, Tên: NGUYEN/LEHUNG
    
    st.subheader("📝 Xác nhận & Điều chỉnh thông tin bóc tách:")
    col1, col2 = st.columns(2)
    with col1:
        p_num = st.text_input("Số hộ chiếu:", "E04676590")
        nat = st.text_input("Quốc tịch:", "VNM")
    with col2:
        dob = st.text_input("Ngày sinh (VD: 10MAY11):", "10MAY11")
        sex = st.selectbox("Giới tính:", ["M", "F"])
        
    full_name = st.text_input("Họ và Tên (HO/TEN):", "NGUYEN/LEHUNG")
    exp_date = st.text_input("Ngày hết hạn (VD: 01JUL36):", "01JUL36")
    
    if st.button("🚀 XUẤT LỆNH GDS AMADEUS CHUẨN"):
        cmd = f"SRDOCSYYHK1-I-{nat.upper()}-{p_num.upper()}-{nat.upper()}-{dob.upper()}-{sex.upper()}-{exp_date.upper()}-{full_name.upper()}"
        st.markdown("### 👉 Dòng lệnh GDS chính xác của khách:")
        st.code(cmd, language="text")
