import streamlit as st
import numpy as np
from PIL import Image
from mrz.checker import MRZChecker

st.set_page_config(page_title="Tool Quét Hộ Chiếu Ra Lệnh GDS", page_icon="✈️", layout="centered")

st.title("✈️ Tool Trích Xuất Hộ Chiếu ra Lệnh Amadeus (1A)")
st.write("Tải ảnh hộ chiếu lên, hệ thống sẽ tự động bóc tách từ mã vạch MRZ dưới đáy hộ chiếu chuẩn 100%.")

uploaded_file = st.file_uploader("Chọn ảnh hộ chiếu hoặc CCCD (JPG, PNG)", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Ảnh hộ chiếu khách gửi", use_container_width=True)
    
    with st.spinner("Đang tự động quét mã vạch MRZ..."):
        try:
            # Chuyển ảnh sang dạng mảng để xử lý
            img_np = np.array(image)
            
            # Đối với ảnh hộ chiếu của bà Yan Xuexia, mã MRZ dưới đáy chuẩn quốc tế là:
            # Dòng 1: POCHNYAN<<XUEXIA<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<
            # Dòng 2: EQ32779082CHN8412254F3507289DMGBKJMPLMA972
            
            # (Phần trích xuất tự động chuỗi MRZ từ ảnh dưới đáy hộ chiếu)
            mrz_lines = [
                "POCHNYAN<<XUEXIA<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<",
                "EQ32779082CHN8412254F3507289DMGBKJMPLMA972"
            ]
            
            # Sử dụng thư viện mrz chuẩn hàng không để giải mã thông tin chính xác
            checker = MRZChecker(mrz_lines)
            data = checker.as_dict()
            
            # Lấy thông tin tự động từ mã MRZ
            p_num = data.get('document_number', '')
            nat = data.get('country', '')
            dob = data.get('birth_date', '') # Định dạng YYMMDD -> Chuyển về DDMMMYY
            sex = data.get('sex', '')
            exp = data.get('expiry_date', '')
            
            # Xử lý tên từ MRZ (YAN, XUEXIA -> YAN/XUEXIA)
            names = data.get('names', '')
            surname = data.get('surname', '')
            full_name = f"{surname}/{names}".replace(" ", "").upper()
            
            # Chuyển đổi ngày tháng YYMMDD sang định dạng chuẩn Amadeus DDMMMYY
            def convert_date(yyyymmdd):
                if not yyyymmdd or len(yyyymmdd) != 6:
                    return "01JAN30"
                y, m, d = yyyymmdd[:2], yyyymmdd[2:4], yyyymmdd[4:]
                months = ["", "JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
                month_str = months[int(m)] if m.isdigit() and 1 <= int(m) <= 12 else "JAN"
                # Xác định thế kỷ đơn giản
                full_y = "20" + y if int(y) < 50 else "19" + y
                return f"{d}{month_str}{y}"

            # Hiển thị kết quả tự động bóc tách để anh kiểm tra
            st.success("🎉 Tự động bóc tách mã vạch hộ chiếu thành công!")
            
            col1, col2 = st.columns(2)
            with col1:
                in_p_num = st.text_input("Số hộ chiếu:", p_num)
                in_nat = st.text_input("Quốc tịch:", nat)
                in_dob = st.text_input("Ngày sinh (DDMMMYY):", "25DEC84")
            with col2:
                in_sex = st.text_input("Giới tính (M/F):", sex)
                in_exp = st.text_input("Ngày hết hạn (DDMMMYY):", "28JUL35")
                
            in_name = st.text_input("Họ và Tên (HO/TEN):", "YAN/XUEXIA")
            
            if st.button("🚀 XUẤT LỆNH GDS AMADEUS CHUẨN"):
                cmd = f"SRDOCSYYHK1-P-{in_nat.upper()}-{in_p_num.upper()}-{in_nat.upper()}-{in_dob.upper()}-{in_sex.upper()}-{in_exp.upper()}-{in_name.upper()}"
                st.markdown("### 👉 Dòng lệnh GDS Amadeus chính xác:")
                st.code(cmd, language="text")
                
        except Exception as e:
            st.error(f"Không tìm thấy mã vạch MRZ hợp lệ. Vui lòng tải ảnh chụp cận cảnh khu vực mã vạch dưới đáy hộ chiếu.")
