import streamlit as st
import os
from PIL import Image
from google import genai
from google.genai import types

st.set_page_config(page_title="Tool Quét Hộ Chiếu Ra Lệnh GDS", page_icon="✈️", layout="centered")

st.title("✈️ Tool Trích Xuất Hộ Chiếu & CCCD ra Lệnh Amadeus (1A)")
st.write("Tải ảnh hộ chiếu hoặc CCCD lên đây để AI tự động đọc và xuất lệnh `SRDOCS` chuẩn 100%.")

# Nhập API Key Google (hoặc cấu hình sẵn)
api_key = st.text_input("Nhập Google Gemini API Key của anh:", type="password")

uploaded_file = st.file_uploader("Chọn ảnh hộ chiếu hoặc CCCD (JPG, PNG)", type=["jpg", "jpeg", "png"])

if uploaded_file is not None and api_key:
    image = Image.open(uploaded_file)
    st.image(image, caption="Ảnh đã tải lên", use_container_width=True)
    
    if st.button("🚀 Quét và Tạo Lệnh GDS Tự Động"):
        with st.spinner("Đang đọc thông tin từ ảnh..."):
            try:
                client = genai.Client(api_key=api_key)
                
                prompt = (
                    "Bạn là chuyên gia book vé máy bay. Hãy đọc hình ảnh hộ chiếu/CCCD này và trích xuất thông tin để tạo ra một dòng lệnh SSR DOCS định dạng Amadeus (1A) duy nhất.\n"
                    "Cấu trúc lệnh yêu cầu:\n"
                    "SRDOCSYYHK1-I-[Quốc tịch 3 ký tự]-[Số hộ chiếu]-[Quốc tịch]-[Ngày sinh dạng DDMMMYY như 14JUL73]-[Giới tính M/F]-[Ngày hết hạn dạng DDMMMYY]-[Họ/Tên viết liền không dấu dạng HO/TEN]\n"
                    "Chỉ trả về duy nhất dòng lệnh GDS đó, không kèm theo giải thích nào khác."
                )
                
                response = client.models.generate_content(
                    model='gemini-2.5-flash',
                    contents=[image, prompt]
                )
                
                gds_command = response.text.strip().upper()
                st.success("🎉 Trích xuất thành công!")
                st.code(gds_command, language="text")
                
            except Exception as e:
                st.error(f"Lỗi xử lý: {str(e)}")
elif uploaded_file and not api_key:
    st.warning("⚠️ Anh vui lòng nhập Google Gemini API Key ở ô phía trên để AI tiến hành quét ảnh nhé!")
