import streamlit as st
from generator.prompt import get_rental_prompt
from generator.engine import generate_agreement
from utils.formatter import format_output
from utils.pdf_generator import create_pdf

st.title("🏠 AI Rental Agreement Generator")

# ---------------- FORM ----------------
with st.form("agreement_form"):

    landlord = st.text_input("Landlord Name")
    tenant = st.text_input("Tenant Name")
    address = st.text_area("Property Address")
    rent = st.number_input("Monthly Rent", min_value=1000)
    deposit = st.number_input("Security Deposit", min_value=1000)
    duration = st.selectbox("Duration", ["11 months", "1 year", "2 years"])

    st.subheader("⚙️ Customize Agreement")

    allow_pets = st.checkbox("Allow Pets")
    include_parking = st.checkbox("Include Parking")
    late_fee = st.checkbox("Include Late Fee Clause")
    maintenance_by_landlord = st.checkbox("Maintenance by Landlord")

    submit = st.form_submit_button("Generate Agreement")

# ---------------- SESSION STATE ----------------
if "generated_text" not in st.session_state:
    st.session_state.generated_text = ""

if "tamil_output" not in st.session_state:
    st.session_state.tamil_output = ""

# ---------------- GENERATE ----------------
if submit:

    data = {
        "landlord": landlord,
        "tenant": tenant,
        "address": address,
        "rent": rent,
        "deposit": deposit,
        "duration": duration,
        "allow_pets": allow_pets,
        "include_parking": include_parking,
        "late_fee": late_fee,
        "maintenance_by_landlord": maintenance_by_landlord
    }

    with st.spinner("Generating agreement..."):
        prompt = get_rental_prompt(data)
        result = generate_agreement(prompt)
        formatted = format_output(result)

    st.session_state.generated_text = formatted
    st.session_state.data = data
    st.session_state.tamil_output = ""  # reset Tamil

# ---------------- DISPLAY ----------------
if st.session_state.generated_text:

    st.subheader("📄 Generated Agreement")

    edited_text = st.text_area(
        "Edit Agreement",
        st.session_state.generated_text,
        height=400
    )

    # -------- Tamil Button --------
    if st.button("Explain in Tamil"):

        with st.spinner("Translating to Tamil..."):
            try:
                tamil = generate_agreement(
                    "Explain this rental agreement in simple Tamil for a normal person. Avoid legal terms:\n\n"
                    + edited_text
                )
                st.session_state.tamil_output = tamil
            except Exception as e:
                st.error(f"Error: {e}")

    # -------- Show Tamil --------
    if st.session_state.tamil_output:
        st.subheader("📘 Tamil Explanation")
        st.write(st.session_state.tamil_output)

    # -------- PDF Download --------
    pdf_file = create_pdf(edited_text, st.session_state.data)

    with open(pdf_file, "rb") as f:
        st.download_button(
            label="📥 Download PDF",
            data=f,
            file_name="rental_agreement.pdf",
            mime="application/pdf"
        )