import streamlit as st

st.set_page_config(page_title="My Project", layout="wide")

st.title("📚 โปรเจคระบบคิดเงินร้านค้า")
st.write("เว็บนี้เป็นโปรเจค Python ")

# ===== แสดงโค้ด =====
code = '''
import streamlit as st

st.title("ระบบคิดเงิน")

name = st.text_input("ชื่อสินค้า")
price = st.number_input("ราคา")
qty = st.number_input("จำนวน")

if st.button("คำนวณ"):
    total = price * qty
    vat = total * 0.07
    net = total + vat
    st.write("ราคารวม", total)
    st.write("VAT", vat)
    st.write("ราคาสุทธิ", net)
'''

st.subheader("โค้ดโปรแกรม")
st.code(code, language='python')
