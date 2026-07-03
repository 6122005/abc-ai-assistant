import streamlit as st
import sys
import os

# Add backend folder to Python path
BACKEND_PATH = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "backend")
)

sys.path.append(BACKEND_PATH)

from database import (
    get_all_products,
    get_dashboard_data,
)

from storage import load_history
from core import generate_reply

st.set_page_config(
    page_title="ABC Electronics AI",
    page_icon="🛒",
    layout="wide"
)

st.title("🏪 ABC Electronics AI Assistant")

st.write(
    "Welcome! This AI helps employees answer customer questions."
)

dashboard = get_dashboard_data()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Products",
        dashboard["total_products"]
    )

with col2:
    st.metric(
        "Categories",
        dashboard["total_categories"]
    )

with col3:
    st.metric(
        "Low Stock",
        dashboard["low_stock"]
    )

with col4:
    st.metric(
        "Total Stock",
        dashboard["total_stock"]
    )


st.divider()

# # customer_message = st.text_area(
# #     "Customer Message",
# #     placeholder="Example: Do you have Samsung TV?"
# # )

# # if st.button("Generate Reply"):

# #     if customer_message.strip() == "":
# #         st.warning("Please enter a customer message.")

# #     else:

# #         reply = generate_reply(customer_message)

# #         st.subheader("AI Reply")

# #         st.success(reply)

# if "customer_message" not in st.session_state:
#     st.session_state.customer_message = ""

# customer_message = st.text_area(
#     "Customer Message",
#     key="customer_message",
#     placeholder="Example: Do you have Samsung TV?"
# )

# if st.button("Generate Reply"):

#     if customer_message.strip() == "":
#         st.warning("Please enter a customer message.")

#     else:

#         reply = generate_reply(customer_message)

#         st.subheader("AI Reply")
#         st.success(reply)

#         # Clear input box
#         st.session_state.customer_message = ""

#         # Refresh page
#         st.rerun()

# st.divider()

# st.subheader("📦 Product Inventory")

# products = get_all_products()

# st.dataframe(products, use_container_width=True)

# st.divider()

# st.subheader("🕒 Conversation History")

# history = load_history()

# if not history:

#     st.info("No conversation yet.")

# else:

#     for chat in history:

#         with st.expander(chat["customer"]):

#             st.write("Customer")

#             st.write(chat["customer"])

#             st.write("AI")

#             st.success(chat["reply"])

# -----------------------------
# Session State
# -----------------------------

if "last_reply" not in st.session_state:
    st.session_state.last_reply = ""

# -----------------------------
# Customer Form
# -----------------------------

st.divider()

with st.form("customer_form", clear_on_submit=True):

    customer_message = st.text_area(
        "Customer Message",
        placeholder="Example: Do you have Samsung TV?"
    )

    submit = st.form_submit_button(
        "🚀 Generate Reply",
        use_container_width=True
    )

if submit:

    if customer_message.strip() == "":

        st.warning("Please enter a customer message.")

    else:

        with st.spinner("🤖 AI is thinking..."):

            reply = generate_reply(customer_message)

        st.session_state.last_reply = reply

# -----------------------------
# Show Reply
# -----------------------------

if st.session_state.last_reply:

    st.subheader("🤖 AI Reply")

    st.success(st.session_state.last_reply)


# =====================================================
# Product Inventory
# =====================================================

st.divider()

st.subheader("📦 Product Inventory")

products = get_all_products()

st.dataframe(products, use_container_width=True)

# =====================================================
# Conversation History
# =====================================================

st.divider()

st.subheader("🕒 Conversation History")

history = load_history()

if len(history) == 0:

    st.info("No conversation yet.")

else:

    for index, chat in enumerate(history):

        with st.expander(f"Conversation {index + 1}"):

            st.markdown("### 👤 Customer")
            st.write(chat["customer"])

            st.markdown("### 🤖 AI")
            st.success(chat["reply"])