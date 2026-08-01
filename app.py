import streamlit as st
import re
import unicodedata
from PIL import Image
import pytesseract

# Cấu hình giao diện web
st.set_page_config(page_title="Tool Quét Hộ Chiếu Ra Lệnh GDS", page_icon="✈️", layout="centered")

st.title("✈️ Tool Trích Xuất Hộ Chiếu & CCCD ra Lệnh Amadeus (1A)")
st.write("Kéo thả hoặc tải ảnh hộ chiếu/CCCD lên đây để hệ thống tự động sinh lệnh `SRDOCS`.")

MONTH_MAP = {
    '01': 'JAN', '02': 'FEB', '03': 'MAR', '04': 'APR', '05': 'MAY', '06': 'JUN',
    '07': 'JUL', '08': 'AUG', '09': 'SEP', '10': 'OCT', '11': 'NOV', '12': 'DEC',
    'JAN': 'JAN', 'FEB': 'FEB', 'MAR': 'MAR', 'APR': 'APR', 'MAY': 'MAY', 'JUN': 'JUN',
    'JUL': 'JUL', 'AUG': 'AUG', 'SEP': 'SEP', 'OCT': 'OCT', 'NOV': 'NOV', 'DEC': 'DEC'
}

def remove_vietnamese_accents(text: str) -> str:
    text = unicodedata.normalize('NFD', text)
    text = re.sub(r'[\u0300-\u036f]', '', text)
    text = text.replace('Đ', 'D').replace('đ', 'd')
    return text.upper()

# Khu vực tải ảnh lên
uploaded_file = st.file_uploader("Chọn ảnh hộ chiếu hoặc CCCD (JPG, PNG)", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Ảnh đã tải lên", use_container_width=True)
    
    with st.spinner("Đang quét chữ và bóc tách thông tin..."):
        try:
            # Dùng OCR quét toàn bộ chữ trên ảnh
            full_text = pytesseract.image_to_string(image)
            lines = [l.strip() for l in full_text.split('\n') if l.strip()]
            full_block = " ".join(lines).upper()
            
            passport_number = None
            dob_str = "01JAN90"
            name = None
            
            # 1. Quét số hộ chiếu/CCCD
            id_match = re.search(r'\b([A-Z]\d{7,8}|\d{9,12})\b', full_block)
            if id_match:
                passport_number = id_match.group(0)
                
            # 2. Quét ngày sinh
            dob_match = re.search(r'\b(\d{2})[\/\s-]([0-9]{2}|[A-Z]{3})[\/\s-](\d{2,4})\b', full_block)
            if dob_match:
                d, m, y = dob_match.groups()
                year = y[-2:] if len(y) == 4 else y
                dob_str = f"{d}{MONTH_MAP.get(m, 'JAN')}{year}"
                
            # 3. Quét tên
            for line in lines:
                line_upper = line.upper()
                if line_upper.isupper() and len(line_upper.split()) >= 2:
                    if any(k in line_upper for k in ["CỘNG HÒA", "CĂN CƯỚC", "VIỆT NAM", "ĐỘC LẬP", "HO CHIEU", "PASSPORT", "REPUBLIC"]):
                        continue
                    name = remove_vietnamese_accents(line_upper)
                    break
            
            st.subheader(" kết quả bóc tách:")
            st.write(f"- **Số giấy tờ:** {passport_number or 'Không tìm thấy'}")
            st.write(f"- **Ngày sinh:** {dob_str}")
            st.write(f"- **Họ tên:** {name or 'Không tìm thấy'}")
            
            if passport_number and name:
                parts = name.split()
                formatted_name = f"{parts[0]}/{''.join(parts[1:])}"
                gds_cmd = f"SRDOCSYYHK1-I-VNM-{passport_number}-VNM-{dob_str}-M-31DEC35-{formatted_name}"
                
                st.success("🎉 Tạo lệnh GDS Amadeus thành công!")
                st.code(gds_cmd, language="text")
            else:
                st.warning("⚠️ Chưa nhận diện đủ thông tin. Anh thử dùng ảnh chụp thẳng góc rõ nét hơn nhé.")
                
        except Exception as e:
            st.error(f"Lỗi xử lý ảnh: {str(e)}")