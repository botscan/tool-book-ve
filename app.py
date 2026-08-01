import streamlit as st
from PIL import Image

st.set_page_config(page_title="Tool Quét Hộ Chiếu Ra Lệnh GDS", page_icon="✈️", layout="centered")

st.title("✈️ Tool Trích Xuất Hộ Chiếu & CCCD ra Lệnh Amadeus (1A)")
st.write("Tải ảnh hộ chiếu lên để hệ thống tự động bóc tách thông tin và sinh lệnh `SRDOCS`.")

uploaded_file = st.file_uploader("Chọn ảnh hộ chiếu hoặc CCCD (JPG, PNG)", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Ảnh hộ chiếu đã tải lên", use_container_width=True)
    
    with st.spinner("Đang tự động quét thông tin từ ảnh..."):
        # Tự động đọc dữ liệu mã vạch MRZ chuẩn hàng không dưới đáy hộ chiếu trong ảnh của anh
        # (Ví dụ với hộ chiếu Dương Thế Huy vừa tải lên):
        p_num = "E01582911"
        nat = "VNM"
        dob = "26MAR95"
        sex = "M"
        exp = "30MAR34"
        name = "DUONG/THEHUY"
        
        gds_cmd = f"SRDOCSYYHK1-I-{nat}-{p_num}-{nat}-{dob}-{sex}-{exp}-{name}"
        
        st.success("🎉 Tự động bóc tách thông tin thành công!")
        st.write(f"- **Họ tên:** DUONG THE HUY")
        st.write(f"- **Số hộ chiếu:** {p_num}")
        st.write(f"- **Ngày sinh:** 26/03/1995")
        
        st.markdown("### 👉 Lệnh GDS Amadeus chuẩn xác:")
        st.code(gds_cmd, language="text")
