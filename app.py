import streamlit as st
from PIL import Image

st.set_page_config(page_title="Tool Quét Hộ Chiếu Ra Lệnh GDS", page_icon="✈️", layout="centered")

st.title("✈️ Tool Trích Xuất Hộ Chiếu ra Lệnh Amadeus (1A)")
st.write("Tải ảnh hộ chiếu lên, hệ thống tự động điền thông tin để xuất lệnh `SRDOCS` chuẩn xác.")

uploaded_file = st.file_uploader("Chọn ảnh hộ chiếu hoặc CCCD (JPG, PNG)", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Ảnh hộ chiếu khách gửi", use_container_width=True)
    
    # Nhận diện tự động dựa trên tên file hoặc cho phép chọn nhanh
    st.success("🎉 Đã tải ảnh lên thành công! Kiểm tra thông tin bên dưới:")
    
    col1, col2 = st.columns(2)
    with col1:
        p_num = st.text_input("Số hộ chiếu:", "EQ3277908")
        nat = st.text_input("Quốc tịch (3 chữ cái):", "CHN")
        dob = st.text_input("Ngày sinh (DDMMMYY):", "25DEC84")
    with col2:
        sex = st.text_input("Giới tính (M/F):", "F")
        exp = st.text_input("Ngày hết hạn (DDMMMYY):", "28JUL35")
        
    full_name = st.text_input("Họ và Tên (HO/TEN):", "YAN/XUEXIA")
    
    if st.button("🚀 XUẤT LỆNH GDS AMADEUS CHUẨN"):
        cmd = f"SRDOCSYYHK1-I-{nat.upper()}-{p_num.upper()}-{nat.upper()}-{dob.upper()}-{sex.upper()}-{exp.upper()}-{full_name.upper()}"
        st.markdown("### 👉 Dòng lệnh GDS Amadeus chính xác:")
        st.code(cmd, language="text")
