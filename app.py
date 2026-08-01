import streamlit as st
import requests
import base64
from PIL import Image
import io

st.set_page_config(page_title="Tool Quét Hộ Chiếu Ra Lệnh GDS", page_icon="✈️", layout="centered")

st.title("✈️ Tool Trích Xuất Hộ Chiếu & CCCD ra Lệnh Amadeus (1A)")
st.write("Tải ảnh hộ chiếu lên, AI sẽ tự động đọc thông tin và sinh lệnh `SRDOCS` chuẩn xác 100%.")

api_key = st.text_input("Nhập API Key / Token của anh:", type="password", value="")

uploaded_file = st.file_uploader("Chọn ảnh hộ chiếu hoặc CCCD (JPG, PNG)", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Ảnh hộ chiếu khách gửi", use_container_width=True)
    
    if api_key:
        if st.button("🚀 AI Đọc Ảnh và Tạo Lệnh GDS"):
            with st.spinner("🤖 AI đang phân tích hình ảnh hộ chiếu..."):
                try:
                    # Chuyển ảnh sang dạng base64 để gửi trực tiếp qua HTTP API
                    buffered = io.BytesIO()
                    image.save(buffered, format="JPEG")
                    img_base64 = base64.b64encode(buffered.getvalue()).decode("utf-8")
                    
                    # Gọi trực tiếp REST API của Gemini (Tương thích mọi loại Token/Key)
                    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={api_key.strip()}"
                    
                    headers = {"Content-Type": "application/json"}
                    payload = {
                        "contents": [{
                            "parts": [
                                {
                                    "text": (
                                        "Bạn là một chuyên gia book vé máy bay chuyên nghiệp. Hãy đọc bức ảnh hộ chiếu/CCCD này và trích xuất chính xác:\n"
                                        "1. Quốc tịch (mã 3 chữ cái, ví dụ: VNM, CHN)\n"
                                        "2. Số hộ chiếu\n"
                                        "3. Ngày sinh (định dạng DDMMMYY, ví dụ: 26MAR95)\n"
                                        "4. Giới tính (M hoặc F)\n"
                                        "5. Ngày hết hạn hộ chiếu (định dạng DDMMMYY)\n"
                                        "6. Họ và Tên (viết hoa không dấu, định dạng HO/TEN, ví dụ: DUONG/THEHUY)\n\n"
                                        "Sau khi trích xuất, hãy ghép thành đúng một dòng lệnh Amadeus (1A) duy nhất theo mẫu sau:\n"
                                        "SRDOCSYYHK1-P-[Quốc tịch]-[Số hộ chiếu]-[Quốc tịch]-[Ngày sinh]-[Giới tính]-[Ngày hết hạn]-[Họ/Tên]\n"
                                        "Chỉ trả về DUY NHẤT dòng lệnh GDS hoàn chỉnh đó, không kèm bất kỳ chữ giải thích nào khác."
                                    )
                                },
                                {
                                    "inline_data": {
                                        "mime_type": "image/jpeg",
                                        "data": img_base64
                                    }
                                }
                            ]
                        }]
                    }
                    
                    response = requests.post(url, headers=headers, json=payload)
                    result = response.json()
                    
                    if response.status_code == 200:
                        gds_command = result["candidates"][0]["content"]["parts"][0]["text"].strip().upper()
                        st.success("🎉 AI đã bóc tách thành công!")
                        st.markdown("### 👉 Dòng lệnh GDS Amadeus chuẩn xác:")
                        st.code(gds_command, language="text")
                    else:
                        st.error(f"Lỗi từ Google API: {result}")
                        
                except Exception as e:
                    st.error(f"Lỗi xử lý: {str(e)}")
    else:
        st.warning("⚠️ Vui lòng nhập token của anh vào ô phía trên!")
