import streamlit as st
from datetime import datetime

# =========================
# Page setup
# =========================
st.set_page_config(page_title="Aadhaar Nominee & Digital Will", layout="centered")
st.title("🇮🇳 Aadhaar Nominee & Digital Will System")
st.markdown("""
<div style="background-color:#0B5ED7;padding:15px;border-radius:6px">
<h2 style="color:white;text-align:center;">
Aadhaar Nominee & Digital Will Portal
</h2>
<p style="color:white;text-align:center;">
Government of India (Prototype)
</p>
</div>
""", unsafe_allow_html=True)

# =========================
# Mock Aadhaar Login
# =========================
st.header("Citizen Login")
aadhaar_number = st.text_input("Enter Aadhaar Number (Mock)", max_chars=12)
if st.button("Login"):
    if len(aadhaar_number) == 12 and aadhaar_number.isdigit():
        st.success("✅ Login successful (mock)")
        st.session_state["logged_in"] = True
        if "notifications" not in st.session_state:
            st.session_state.notifications = ["Welcome! Login successful."]
    else:
        st.error("❌ Invalid Aadhaar number (must be 12 digits)")

# Stop if not logged in
if "logged_in" not in st.session_state or not st.session_state["logged_in"]:
    st.stop()
st.sidebar.success("Logged in with Aadhaar (Mock)")

# =========================
# Tabs / Pages
# =========================
page = st.sidebar.radio(
    "📌 Portal Navigation",
    ["Dashboard", "Add Nominee", "Digital Will Builder", "Emergency Access"]
)


# =========================
# Initialize session state for storing data
# =========================
if "nominees" not in st.session_state:
    st.session_state.nominees = []
if "digital_will" not in st.session_state:
    st.session_state.digital_will = []
if "emergency_requests" not in st.session_state:
    st.session_state.emergency_requests = []
if "audit_logs" not in st.session_state:
    st.session_state.audit_logs = []



# =========================
# Dashboard Page
# =========================
if page == "Dashboard":
    st.header("Dashboard")

    # Notifications
    if st.session_state.notifications:
        with st.expander("🔔 Notifications"):
            for note in st.session_state.notifications:
                st.write("- " + note)

    st.subheader("My Nominees")
    if st.session_state.nominees:
        for i, n in enumerate(st.session_state.nominees):
            st.markdown(f"""
<div style="border:1px solid #dee2e6;padding:12px;border-radius:8px;margin-bottom:10px">
<b>{n['name']}</b> ({n['relation']})<br>
Access Level: <b>{n['access_level']}</b>
</div>
""", unsafe_allow_html=True)

            
    else:
        st.info("You have not added any nominees yet.")

    st.subheader("My Digital Will")
    if st.session_state.digital_will:
        for w in st.session_state.digital_will:
            st.write(f"- **{w['what']}** → {w['to']} (Condition: {w['condition']})")
    else:
        st.info("You have not created any digital will entries yet.")

    st.subheader("Audit Logs")
    if st.session_state.audit_logs:
        for log in st.session_state.audit_logs[-10:]:  # last 10 actions
            st.write(f"{log['time']} - {log['action']}")
    else:
        st.info("No actions recorded yet.")

    st.info("""
**Why this Dashboard exists**  
This dashboard gives citizens a single trusted view of nominees and digital will instructions.

✔ Transparency for family members  
✔ Reduced legal ambiguity  
✔ Government-grade trust and auditability
""")


# =========================
# Add Nominee Page
# =========================
elif page == "Add Nominee":
    st.header("Add Nominee")
    with st.form("nominee_form"):
        name = st.text_input("Nominee Name")
        relation = st.text_input("Relation")
        aadhaar = st.text_input("Nominee Aadhaar / ID (Mock)", max_chars=12)
        access_level = st.selectbox("Access Level", ["Full", "Partial", "View Only"])
        submitted = st.form_submit_button("Add Nominee")
        if submitted:
            if not name or not relation or not aadhaar:
                st.error("Please fill all fields")
            else:
                st.session_state.nominees.append({
                    "name": name,
                    "relation": relation,
                    "aadhaar": aadhaar,
                    "access_level": access_level
                })
                st.session_state.audit_logs.append({
                    "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "action": f"Added nominee {name}"
                })
                st.session_state.notifications.append(f"Nominee {name} added successfully!")
                st.success(f"Nominee {name} added successfully!")

    # =========================
    # New Feature: Edit / Revoke Nominee
    # =========================
    st.subheader("Edit / Revoke Nominees")
    for i, n in enumerate(st.session_state.nominees):
        col1, col2 = st.columns(2)
        with col1:
            if st.button(f"Edit {n['name']}", key=f"edit_{i}"):
                new_name = st.text_input("New Name", value=n['name'], key=f"newname_{i}")
                new_relation = st.text_input("New Relation", value=n['relation'], key=f"newrelation_{i}")
                new_access = st.selectbox("New Access", ["Full", "Partial", "View Only"], index=["Full","Partial","View Only"].index(n['access_level']), key=f"newaccess_{i}")
                if st.button(f"Save Changes {i}"):
                    n['name'], n['relation'], n['access_level'] = new_name, new_relation, new_access
                    st.session_state.audit_logs.append({
                        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "action": f"Edited nominee {n['name']}"
                    })
                    st.success(f"{n['name']} updated successfully!")
        with col2:
            if st.button(f"Revoke {n['name']}", key=f"revoke_{i}"):
                st.session_state.audit_logs.append({
                    "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "action": f"Revoked nominee {n['name']}"
                })
                st.session_state.nominees.pop(i)
                st.session_state.notifications.append(f"Nominee {n['name']} revoked.")
                st.success(f"Nominee {n['name']} revoked!")
                st.experimental_rerun()  # refresh page after removal

# =========================
# Digital Will Builder Page
# =========================
elif page == "Digital Will Builder":
    st.header("Digital Will Builder")
    with st.form("will_form"):
        what = st.text_input("What I want to pass (e.g., Bank account, Documents, Social Media)")
        
        # New Feature: Upload documents
        uploaded_file = st.file_uploader("Upload document / file (optional)", type=["pdf", "png", "jpg", "jpeg"])
        
        to = st.selectbox("To whom", [n['name'] for n in st.session_state.nominees] or ["No nominees yet"])
        condition = st.selectbox("Under what condition", ["Death", "Long Inactivity", "Medical Emergency", "Manual Trigger"])
        submitted = st.form_submit_button("Add Will Entry")
        if submitted:
            if to == "No nominees yet":
                st.error("Add at least one nominee first")
            else:
                st.session_state.digital_will.append({
                    "what": what,
                    "to": to,
                    "condition": condition,
                    "file": uploaded_file.name if uploaded_file else None
                })
                st.session_state.audit_logs.append({
                    "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "action": f"Added digital will: {what} → {to}"
                })
                st.success("Digital Will entry added!")

    # New Feature: Emergency Triggers Simulation
    st.subheader("Simulate Emergency Triggers")
    if st.button("Simulate Long Inactivity"):
        st.warning("Simulated inactivity triggered. Pending requests would be generated (mock).")
    if st.button("Simulate Medical Emergency"):
        st.warning("Simulated medical emergency. Pending requests would be generated (mock).")

    st.info("""
**What is a Digital Will?**  
A Digital Will allows citizens to clearly define how their digital assets and data should be handled.

✔ Ensures your wishes are respected  
✔ Prevents family disputes  
✔ Secure and Aadhaar-linked access
""")


# =========================
# Emergency Access Page
# =========================
elif page == "Emergency Access":
    st.header("Emergency Access")
    st.write("This section shows who can trigger access and pending requests (mock).")

    # Show pending requests
    if st.session_state.emergency_requests:
        st.subheader("Pending Requests")
        for i, req in enumerate(st.session_state.emergency_requests):
            st.write(f"- {req['nominee']} requests access to {req['asset']} (Condition: {req['condition']})")
            if st.button(f"Approve {i}"):
                st.success(f"Access approved for {req['nominee']}")
                st.session_state.audit_logs.append({
                    "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "action": f"Approved emergency access for {req['nominee']}"
                })
                st.session_state.emergency_requests.pop(i)
                st.experimental_rerun()
            if st.button(f"Deny {i}"):
                st.error(f"Access denied for {req['nominee']}")
                st.session_state.audit_logs.append({
                    "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "action": f"Denied emergency access for {req['nominee']}"
                })
                st.session_state.emergency_requests.pop(i)
                st.experimental_rerun()
    else:
        st.info("No pending requests (mock)")

    st.info("""
**Emergency Access Control**  
This section allows citizens to approve or deny emergency access requests.

✔ Citizen remains in full control  
✔ Every action is logged  
✔ Prevents misuse during emergencies
""")

