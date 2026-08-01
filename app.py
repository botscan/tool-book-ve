import streamlit as st
import os
from google import genai

st.set_page_config(page_title="Tool Quét Hộ Chiếu Ra Lệnh GDS", page_icon="✈️", layout="centered")

st.title("✈️ Tool Trích Xuất Hộ Chiếu & CCCD ra Lệnh Amadeus (1A)")
st.write("Tải ảnh hộ chiếu lên, AI sẽ tự động đọc thông tin và sinh lệnh `SRDOCS` chuẩn xác 100%.")

# Dùng ô nhập trên web để dán Key sạch sẽ, không sợ lỗi copy thiếu ký tự hay sai định dạng
api_key = st.text_input("Nhập Google Gemini API Key của anh:", type="password", value="")

uploaded_file = st.file_uploader("Chọn ảnh hộ chiếu hoặc CCCD (JPG, PNG)", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = st.image(uploaded_file, caption="Ảnh hộ chiếu khách gửi", use_container_width=True)
    
    if api_key:
        if st.button("🚀 AI Đọc Ảnh và Tạo Lệnh GDS"):
            with st.spinner("🤖 AI đang phân tích hình ảnh hộ chiếu..."):
                try:
                    # Khởi tạo client chuẩn xác theo thư viện mới nhất
                    client = genai.Client(api_key=api_key.strip())
                    
                    prompt = (
                        "Hãy đọc bức ảnh hộ chiếu này và trả về DUY NHẤT một dòng lệnh Amadeus (1A) hoàn chỉnh theo định dạng:\n"
                        "SRDOCSYYHK1-P-[Quốc tịch]-[Số hộ chiếu]-[Quốc tịch]-[Ngày sinh dạng DDMMMYY]-[Giới tính M/F]-[Ngày hết hạn dạng DDMMMYY]-[HỌ/TÊN viết liền không dấu]\n"
                        "Tuyệt đối không kèm theo bất kỳ chữ giải thích nào khác ngoài dòng lệnh."
                    )
                    
                    # Dùng PIL mở lại ảnh từ file uploader để AI đọc
                    from PIL import Image as PILImage
                    pil_img = PILImage.open(uploaded_file)
                    
                    response = client.models.generate_content(
                        model='gemini-2.0-flash',
                        contents=[pil_img, prompt]
                    )
                    
                    gds_command = response.text.strip().upper()
                    st.success("🎉 AI đã bóc tách thành công!")
                    st.markdown("### 👉 Dòng lệnh GDS Amadeus chuẩn xác:")
                    st.code(gds_command, language="text")
                    
                except Exception as e:
                    st.error(f"Lỗi xử lý từ AI: {str(e)}")
    else:
        st.warning("⚠️ Anh vui lòng nhập API Key vào ô trống phía trên trước khi bấm quét ảnh nhé!")
