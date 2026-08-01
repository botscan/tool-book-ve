import streamlit as st
import os
from PIL import Image
import google.generativeai as genai

st.set_page_config(page_title="Tool Quét Hộ Chiếu Ra Lệnh GDS", page_icon="✈️", layout="centered")

st.title("✈️ Tool Trích Xuất Hộ Chiếu & CCCD ra Lệnh Amadeus (1A)")
st.write("Tải ảnh hộ chiếu lên, AI sẽ tự động đọc thông tin và sinh lệnh `SRDOCS` chuẩn xác 100%.")

# Ô nhập API Key hoặc token AQ của anh
api_key = st.text_input("Nhập API Key / Token của anh:", type="password", value="")

uploaded_file = st.file_uploader("Chọn ảnh hộ chiếu hoặc CCCD (JPG, PNG)", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Ảnh hộ chiếu khách gửi", use_container_width=True)
    
    if api_key:
        if st.button("🚀 AI Đọc Ảnh và Tạo Lệnh GDS"):
            with st.spinner("🤖 AI đang phân tích hình ảnh hộ chiếu..."):
                try:
                    # Cấu hình bằng thư viện tương thích với token AQ
                    genai.configure(api_key=api_key.strip())
                    
                    # Sử dụng model flash đời ổn định
                    model = genai.GenerativeModel('gemini-1.5-flash')
                    
                    prompt = (
                        "Bạn là một chuyên gia book vé máy bay chuyên nghiệp. Hãy đọc bức ảnh hộ chiếu/CCCD này và trích xuất chính xác:\n"
                        "1. Quốc tịch (mã 3 chữ cái, ví dụ: VNM, CHN)\n"
                        "2. Số hộ chiếu\n"
                        "3. Ngày sinh (định dạng DDMMMYY, ví dụ: 26MAR95)\n"
                        "4. Giới tính (M hoặc F)\n"
                        "5. Ngày hết hạn hộ chiếu (định dạng DDMMMYY)\n"
                        "6. Họ và Tên (viết hoa không dấu, định dạng HO/TEN, ví dụ: DUONG/THEHUY)\n\n"
                        "Sau khi trích xuất, hãy ghép thành đúng một dòng lệnh Amadeus (1A) duy nhất theo mẫu sau:\n"
                        "SRDOCSYYHK1-I-[Quốc tịch]-[Số hộ chiếu]-[Quốc tịch]-[Ngày sinh]-[Giới tính]-[Ngày hết hạn]-[Họ/Tên]\n"
                        "Chỉ trả về DUY NHẤT dòng lệnh GDS hoàn chỉnh đó, không kèm bất kỳ chữ giải thích nào khác."
                    )
                    
                    response = model.generate_content([image, prompt])
                    gds_command = response.text.strip().upper()
                    
                    st.success("🎉 AI đã bóc tách thành công!")
                    st.markdown("### 👉 Dòng lệnh GDS Amadeus chuẩn xác:")
                    st.code(gds_command, language="text")
                    
                except Exception as e:
                    st.error(f"Lỗi xử lý từ AI: {str(e)}")
    else:
        st.warning("⚠️ Vui lòng nhập token của anh vào ô phía trên trước khi bấm quét nhé!")
