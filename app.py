import os
import mysql.connector
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

st.set_page_config(
    page_title="ShopSense AI",
    page_icon="🛍️",
    layout="wide"
)

st.title("🛍️ ShopSense AI")
st.subheader("Intelligent E-Commerce Analytics")
st.write("Ask questions about your ShopSense business data.")

@st.cache_data(ttl=300)
def get_business_data():
    conn = mysql.connector.connect(
        host="localhost",
        port=3307,
        user="shopsense_import",
        password=os.getenv("DB_PASSWORD"),
        database="shopsense"
    )

    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            COUNT(*),
            SUM(CASE WHEN status = 'delivered'
                THEN total_amount ELSE 0 END),
            SUM(CASE WHEN status = 'delivered'
                THEN 1 ELSE 0 END),
            SUM(CASE WHEN status = 'returned'
                THEN 1 ELSE 0 END)
        FROM orders
    """)
    metrics = cursor.fetchone()

    cursor.execute("""
        SELECT channel, COUNT(*), ROUND(SUM(total_amount), 2)
        FROM orders
        WHERE status = 'delivered'
        GROUP BY channel
        ORDER BY SUM(total_amount) DESC
    """)
    channels = cursor.fetchall()

    cursor.execute("""
        SELECT status, COUNT(*)
        FROM orders
        GROUP BY status
    """)
    statuses = cursor.fetchall()

    cursor.close()
    conn.close()

    return metrics, channels, statuses


try:
    metrics, channels, statuses = get_business_data()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Orders", f"{metrics[0]:,}")
    col2.metric("Delivered Revenue", f"₹{metrics[1]:,.2f}")
    col3.metric("Delivered Orders", f"{metrics[2]:,}")

    st.divider()

    st.subheader("💬 Ask Your Business Question")

    question = st.text_input(
        "Enter your question",
        placeholder="Which channel generates the highest revenue?"
    )

    if st.button("Generate AI Insights", type="primary"):
        if question.strip():

            client = Groq(api_key=os.getenv("GROQ_API_KEY"))

            business_data = f"""
            Overall Metrics: {metrics}
            Channel Performance: {channels}
            Order Status: {statuses}
            """

            with st.spinner("AI is analyzing your business data..."):

                response = client.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    messages=[
                        {
                            "role": "system",
                            "content": (
                                "You are a professional e-commerce business analyst. "
                                "All monetary values are in Indian Rupees (INR). "
                                "Always use ₹, never $. "
                                "Use only the supplied data. "
                                "Never invent numbers. "
                                "Give clear business insights and suggestions."
                            )
                        },
                        {
                            "role": "user",
                            "content": f"""
                            Business Data:
                            {business_data}

                            Question:
                            {question}
                            """
                        }
                    ]
                )

            st.subheader("📊 AI Business Insights")
            st.write(response.choices[0].message.content)

        else:
            st.warning("Please enter a business question.")

except Exception as e:
    st.error("Unable to load business data or connect to AI.")
    st.caption(str(e))