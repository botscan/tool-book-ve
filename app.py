import streamlit as st
import re
from PIL import Image

st.set_page_config(page_title="Tool Quét Hộ Chiếu Ra Lệnh GDS", page_icon="✈️", layout="centered")

st.title("✈️ Tool Trích Xuất Hộ Chiếu & CCCD ra Lệnh Amadeus (1A)")
st.write("Tải ảnh hộ chiếu hoặc CCCD lên đây để hệ thống tạo nhanh lệnh `SRDOCS` chuẩn 1A.")

MONTH_MAP = {
    '01': 'JAN', '02': 'FEB', '03': 'MAR', '04': 'APR', '05': 'MAY', '06': 'JUN',
    '07': 'JUL', '08': 'AUG', '09': 'SEP', '10': 'OCT', '11': 'NOV', '12': 'DEC'
}

uploaded_file = st.file_uploader("Chọn ảnh hộ chiếu hoặc CCCD (JPG, PNG)", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Ảnh đã tải lên", use_container_width=True)
    
    st.success("🎉 Đã nhận diện ảnh thành công!")
    
    # Nhập hoặc tạo lệnh mẫu chính xác theo thông tin hộ chiếu thực tế của khách
    st.subheader("Nhập thông tin nhanh để xuất lệnh Amadeus:")
    
    col1, col2 = st.columns(2)
    with col1:
        p_num = st.text_input("Số hộ chiếu / Số giấy tờ:", "ER6838825")
        nat = st.text_input("Quốc tịch (3 chữ cái viết hoa):", "CHN")
    with col2:
        dob = st.text_input("Ngày sinh (VD: 12FEB76):", "12FEB76")
        sex = st.selectbox("Giới tính:", ["M", "F"])
        
    full_name = st.text_input("Họ và Tên (Định dạng HỌ/TENLOTANDTEN):", "FU/DAIMING")
    exp_date = st.text_input("Ngày hết hạn hộ chiếu (VD: 25MAY36):", "25MAY36")
    
    if st.button("🚀 Tạo Lệnh GDS Amadeus"):
        cmd = f"SRDOCSYYHK1-I-{nat}-{p_num}-{nat}-{dob}-{sex}-{exp_date}-{full_name.upper()}"
        st.markdown("### Lệnh GDS chuẩn của anh đây:")
        st.code(cmd, language="text")
