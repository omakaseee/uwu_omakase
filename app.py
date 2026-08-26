import streamlit as st
import pandas as pd
from datetime import date

# ==========================================
# ตั้งค่าหน้าเว็บ
# ==========================================

st.set_page_config(
    page_title="Omakase UwU",
    page_icon="🍣",
    layout="centered"
)

# ==========================================
# CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #fff7fb;
}

.title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #d85b91;
}

.subtitle {
    text-align: center;
    color: #777;
    font-size: 17px;
    margin-bottom: 25px;
}

.box {
    background-color: white;
    padding: 25px;
    border-radius: 20px;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.08);
    margin-bottom: 20px;
}

.success-box {
    background-color: white;
    padding: 30px;
    border-radius: 20px;
    text-align: center;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.08);
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SESSION STATE
# ==========================================

if "page" not in st.session_state:
    st.session_state.page = "home"

if "customer_type" not in st.session_state:
    st.session_state.customer_type = None

if "customer_login" not in st.session_state:
    st.session_state.customer_login = False

if "customer_name" not in st.session_state:
    st.session_state.customer_name = ""

if "booking" not in st.session_state:
    st.session_state.booking = None

if "employee_login" not in st.session_state:
    st.session_state.employee_login = False


# ==========================================
# หน้าแรก
# ==========================================

if st.session_state.page == "home":

    st.markdown(
        '<div class="title">🍣 Omakase UwU</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">ยินดีต้อนรับ 💗</div>',
        unsafe_allow_html=True
    )

    st.markdown('<div class="box">', unsafe_allow_html=True)

    st.subheader("คุณต้องการเข้าใช้งานในฐานะใด?")

    st.write("")

    # ลูกค้า
    if st.button(
        "🍣 ลูกค้า",
        use_container_width=True
    ):

        st.session_state.page = "customer_login"

        st.rerun()

    st.write("")

    # พนักงาน
    if st.button(
        "👩‍💼 พนักงาน",
        use_container_width=True
    ):

        st.session_state.page = "employee_login"

        st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)


# ==========================================
# หน้าลูกค้า - เลือก Username / Email
# ==========================================

elif st.session_state.page == "customer_login":

    st.markdown(
        '<div class="title">💗 ลงชื่อผู้ใช้</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">เลือกวิธีลงชื่อเข้าใช้</div>',
        unsafe_allow_html=True
    )

    # ------------------------------------------
    # ยังไม่ได้เลือก
    # ------------------------------------------

    if st.session_state.customer_type is None:

        st.markdown('<div class="box">', unsafe_allow_html=True)

        if st.button(
            "👤 ใช้ Username",
            use_container_width=True
        ):

            st.session_state.customer_type = "username"

            st.rerun()

        st.write("")

        if st.button(
            "📧 ใช้ Email",
            use_container_width=True
        ):

            st.session_state.customer_type = "email"

            st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)


    # ==========================================
    # USERNAME
    # ==========================================

    elif st.session_state.customer_type == "username":

        st.markdown('<div class="box">', unsafe_allow_html=True)

        username = st.text_input(
            "ชื่อผู้ใช้",
            placeholder="กรอก Username"
        )

        password = st.text_input(
            "รหัสผ่าน",
            type="password",
            placeholder="กรอก Password"
        )

        if st.button(
            "เข้าสู่ระบบ",
            use_container_width=True
        ):

            # IF / ELIF / ELSE

            if username == "":
                st.error("กรุณากรอกชื่อผู้ใช้")

            elif password == "":
                st.error("กรุณากรอกรหัสผ่าน")

            elif len(username) < 3:
                st.error(
                    "ชื่อผู้ใช้ต้องมีอย่างน้อย 3 ตัวอักษร"
                )

            elif len(password) < 4:
                st.error(
                    "รหัสผ่านต้องมีอย่างน้อย 4 ตัวอักษร"
                )

            else:

                st.session_state.customer_name = username
                st.session_state.customer_login = True
                st.session_state.page = "booking"

                st.rerun()

        if st.button(
            "⬅️ กลับ",
            use_container_width=True
        ):

            st.session_state.customer_type = None

            st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)


    # ==========================================
    # EMAIL
    # ==========================================

    elif st.session_state.customer_type == "email":

        st.markdown('<div class="box">', unsafe_allow_html=True)

        email = st.text_input(
            "อีเมล",
            placeholder="example@gmail.com"
        )

        password = st.text_input(
            "รหัสผ่าน",
            type="password",
            placeholder="กรอก Password"
        )

        if st.button(
            "เข้าสู่ระบบ",
            use_container_width=True
        ):

            # IF / ELIF / ELSE

            if email == "":
                st.error("กรุณากรอกอีเมล")

            elif "@" not in email:
                st.error("รูปแบบอีเมลไม่ถูกต้อง")

            elif "." not in email:
                st.error("รูปแบบอีเมลไม่ถูกต้อง")

            elif password == "":
                st.error("กรุณากรอกรหัสผ่าน")

            elif len(password) < 4:
                st.error(
                    "รหัสผ่านต้องมีอย่างน้อย 4 ตัวอักษร"
                )

            else:

                st.session_state.customer_name = email
                st.session_state.customer_login = True
                st.session_state.page = "booking"

                st.rerun()

        if st.button(
            "⬅️ กลับ",
            use_container_width=True
        ):

            st.session_state.customer_type = None

            st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)


# ==========================================
# หน้าพนักงาน
# ==========================================

elif st.session_state.page == "employee_login":

    st.markdown(
        '<div class="title">👩‍💼 พนักงาน</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">สำหรับพนักงานร้านเท่านั้น</div>',
        unsafe_allow_html=True
    )

    st.markdown('<div class="box">', unsafe_allow_html=True)

    employee_username = st.text_input(
        "ชื่อผู้ใช้"
    )

    employee_password = st.text_input(
        "รหัสผ่าน",
        type="password"
    )

    if st.button(
        "🔐 เข้าสู่ระบบ",
        use_container_width=True
    ):

        # ======================================
        # IF / ELIF / ELSE
        # ======================================

        if employee_username == "":
            st.error("กรุณากรอกชื่อผู้ใช้")

        elif employee_password == "":
            st.error("กรุณากรอกรหัสผ่าน")

        elif (
            employee_username == "omakase"
            and employee_password == "uwu"
        ):

            st.session_state.employee_login = True
            st.session_state.page = "employee"

            st.rerun()

        else:

            st.error(
                "ชื่อผู้ใช้หรือรหัสผ่านไม่ถูกต้อง ❌"
            )

    if st.button(
        "⬅️ กลับหน้าแรก",
        use_container_width=True
    ):

        st.session_state.page = "home"

        st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)


# ==========================================
# หน้าจองโต๊ะ
# ==========================================

elif st.session_state.page == "booking":

    # ป้องกันคนที่ยังไม่ได้ Login
    if not st.session_state.customer_login:

        st.session_state.page = "customer_login"

        st.rerun()

    else:

        st.markdown(
            '<div class="title">🍣 จองโต๊ะ</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="subtitle">กรอกข้อมูลการจอง</div>',
            unsafe_allow_html=True
        )

        st.markdown('<div class="box">', unsafe_allow_html=True)

        st.write(
            f"👋 สวัสดี **{st.session_state.customer_name}**"
        )

        booking_name = st.text_input(
            "ชื่อสำหรับการจอง",
            placeholder="ชื่อของคุณ"
        )

        booking_date = st.date_input(
            "วันที่ต้องการจอง",
            min_value=date.today()
        )

        booking_time = st.selectbox(
            "เวลา",
            [
                "11:00",
                "12:00",
                "13:00",
                "14:00",
                "17:00",
                "18:00",
                "19:00",
                "20:00"
            ]
        )

        people = st.selectbox(
            "จำนวนคน",
            [1, 2, 3, 4, 5, 6, 7, 8]
        )

        if st.button(
            "💗 ยืนยันการจอง",
            use_container_width=True
        ):

            # IF / ELSE

            if booking_name == "":
                st.error(
                    "กรุณากรอกชื่อสำหรับการจอง"
                )

            elif people < 1:
                st.error(
                    "จำนวนคนไม่ถูกต้อง"
                )

            else:

                st.session_state.booking = {
                    "ชื่อผู้จอง": booking_name,
                    "ผู้ใช้": st.session_state.customer_name,
                    "วันที่": booking_date.strftime("%d/%m/%Y"),
                    "เวลา": booking_time,
                    "จำนวนคน": people
                }

                st.session_state.page = "success"

                st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)


# ==========================================
# หน้าจองสำเร็จ
# ==========================================

elif st.session_state.page == "success":

    booking = st.session_state.booking

    st.markdown(
        '<div class="title">🎉 จองสำเร็จ!</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Omakase UwU 💗</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="success-box">',
        unsafe_allow_html=True
    )

    st.subheader("🍣 รายละเอียดการจอง")

    st.write(
        f"👤 **ชื่อ:** {booking['ชื่อผู้จอง']}"
    )

    st.write(
        f"📅 **วันที่:** {booking['วันที่']}"
    )

    st.write(
        f"⏰ **เวลา:** {booking['เวลา']}"
    )

    st.write(
        f"👥 **จำนวน:** {booking['จำนวนคน']} คน"
    )

    st.divider()

    st.warning(
        "📸 กรุณาแคปหน้าจอเพื่อเป็นหลักฐานการจอง"
    )

    if st.button(
        "🏠 กลับหน้าแรก",
        use_container_width=True
    ):

        st.session_state.customer_login = False
        st.session_state.customer_type = None
        st.session_state.customer_name = ""
        st.session_state.page = "home"

        st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)


# ==========================================
# หน้าพนักงาน
# ==========================================

elif st.session_state.page == "employee":

    # ตรวจสอบว่าพนักงาน Login จริงหรือไม่
    if not st.session_state.employee_login:

        st.session_state.page = "employee_login"

        st.rerun()

    else:

        st.markdown(
            '<div class="title">👩‍💼 หน้าพนักงาน</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="subtitle">รายการจองโต๊ะ</div>',
            unsafe_allow_html=True
        )

        st.markdown('<div class="box">', unsafe_allow_html=True)

        st.subheader("📋 มีใครจองโต๊ะแล้วบ้าง?")

        # ------------------------------------------
        # ตรงนี้เป็นตัวอย่างข้อมูลการจอง
        # ------------------------------------------

        if st.session_state.booking is None:

            st.info(
                "ตอนนี้ยังไม่มีข้อมูลการจอง"
            )

        else:

            booking = st.session_state.booking

            data = pd.DataFrame([booking])

            st.dataframe(
                data,
                use_container_width=True,
                hide_index=True
            )

        st.markdown("</div>", unsafe_allow_html=True)

        if st.button(
            "🚪 ออกจากระบบ",
            use_container_width=True
        ):

            st.session_state.employee_login = False
            st.session_state.page = "home"

            st.rerun()
