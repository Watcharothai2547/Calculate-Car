import streamlit as st

# 1. กำหนดค่าคงที่
car_rate = 4.0 # บาท/กม. สำหรับรถยนต์ใช้น้ำมัน
ev_rate = 1.0  # บาท/กม. สำหรับรถไฟฟ้า

# 2. ฟังก์ชันหลักของแอป Streamlit
def main():
    # --- การกำหนดค่าหน้า (Page Configuration) ---
    st.set_page_config(
        page_title="คำนวณค่าใช้จ่ายการเดินทาง",
        page_icon="🚗",
        layout="centered",
        initial_sidebar_state="collapsed"
    )

    # --- ส่วนหัว (Header) ---
    st.title('💰 คำนวณค่าใช้จ่ายการเดินทาง 🛣️')
    st.markdown("เครื่องมือนี้ช่วยประเมินค่าใช้จ่ายในการเดินทางโดยอิงจากระยะทางและประเภทของยานพาหนะ")
    st.markdown("---")

    # --- ส่วนของการป้อนข้อมูล (Input Section) ---
    with st.container(border=True):
        st.subheader("📍 ป้อนข้อมูลการเดินทาง")

        # Input ระยะทาง
        distance = st.number_input(
            'ระบุระยะทางที่ต้องการเดินทาง (กิโลเมตร):', 
            min_value=0.0, 
            value=100.0, # กำหนดค่าเริ่มต้น
            step=5.0,
            format="%.2f"
        )

        st.markdown("---")

        # Input ยานพาหนะ
        vehicle_options = {
            '1': 'รถยนต์ใช้น้ำมัน (Car)',
            '2': 'รถไฟฟ้า (EV)'
        }
        
        # แสดงอัตราค่าใช้จ่ายในรูปแบบ metric เพื่อความชัดเจน
        col1, col2 = st.columns(2)
        with col1:
            st.metric(label="⛽ อัตราสำหรับรถยนต์ใช้น้ำมัน", value=f"{car_rate:.2f} บาท/กม.")
        with col2:
            st.metric(label="🔋 อัตราสำหรับรถไฟฟ้า", value=f"{ev_rate:.2f} บาท/กม.")

        st.markdown("---")

        vehicle_choice = st.radio(
            'กรุณาเลือกยานพาหนะ:',
            list(vehicle_options.keys()),
            key="vehicle_select",
            horizontal=True, # จัดเรียงแนวนอน
            format_func=lambda x: vehicle_options[x] 
        )
        
    # --- ปุ่มคำนวณ (Calculation Button) ---
    if st.button('🚀 คำนวณค่าใช้จ่าย', use_container_width=True, type="primary"):
        # ตรวจสอบว่าระยะทางมากกว่า 0 หรือไม่
        if distance <= 0:
            st.error("⚠️ กรุณาระบุระยะทางที่มากกว่า 0 กิโลเมตร")
            return

        cost = 0.0
        type_name = ""
        rate_display = 0.0

        # คำนวณค่าใช้จ่ายตามประเภทรถ
        if vehicle_choice == '1':
            cost = distance * car_rate
            type_name = vehicle_options['1']
            rate_display = car_rate
        elif vehicle_choice == '2':
            cost = distance * ev_rate
            type_name = vehicle_options['2']
            rate_display = ev_rate

        # --- ส่วนแสดงผลลัพธ์ (Result Section) ---
        st.markdown("<br>", unsafe_allow_html=True) # เพิ่มช่องว่าง
        st.balloons() # เพิ่ม effect เมื่อคำนวณสำเร็จ

        with st.expander("✨ ดูสรุปผลการคำนวณค่าใช้จ่าย", expanded=True):
            st.subheader('✅ สรุปผลการคำนวณ')

            # แสดงรายละเอียดในรูปแบบคอลัมน์
            col_d, col_v, col_r = st.columns(3)
            
            with col_d:
                st.metric(label="ระยะทางรวม", value=f"{distance:.2f}", delta="กิโลเมตร")
            with col_v:
                st.metric(label="ยานพาหนะที่ใช้", value=f"{type_name}")
            with col_r:
                st.metric(label="อัตราค่าใช้จ่าย", value=f"{rate_display:.2f}", delta="บาท/กม.")
            
            st.markdown("---")
            
            # แสดงค่าใช้จ่ายรวม
            st.info(f'**💰 ค่าใช้จ่ายรวมสำหรับการเดินทาง {distance:.2f} กม. คือ:**')
            st.markdown(f'## **{cost:,.2f} บาท**')
            
            st.caption('หมายเหตุ: การคำนวณนี้เป็นค่าประมาณเบื้องต้นเท่านั้น')

if __name__ == "__main__":
    main()
