import os
import mysql.connector
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

# Connect AI
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Connect MySQL
conn = mysql.connector.connect(
    host="localhost",
    port=3307,
    user="shopsense_import",
    password=os.getenv("DB_PASSWORD"),
    database="shopsense"
)

cursor = conn.cursor()

# 1. Overall business metrics
cursor.execute("""
SELECT
    COUNT(*) AS total_orders,
    SUM(CASE WHEN status = 'delivered'
        THEN total_amount ELSE 0 END) AS delivered_revenue,
    SUM(CASE WHEN status = 'delivered'
        THEN 1 ELSE 0 END) AS delivered_orders,
    SUM(CASE WHEN status = 'returned'
        THEN 1 ELSE 0 END) AS returned_orders
FROM orders
""")

metrics = cursor.fetchone()

# 2. Channel performance
cursor.execute("""
SELECT channel, COUNT(*) AS orders,
       ROUND(SUM(total_amount), 2) AS revenue
FROM orders
WHERE status = 'delivered'
GROUP BY channel
ORDER BY revenue DESC
""")

channels = cursor.fetchall()

# 3. Order status
cursor.execute("""
SELECT status, COUNT(*)
FROM orders
GROUP BY status
""")

statuses = cursor.fetchall()

# Prepare business data
business_data = f"""
Overall Metrics:
Total Orders: {metrics[0]}
Delivered Revenue: {metrics[1]}
Delivered Orders: {metrics[2]}
Returned Orders: {metrics[3]}

Channel Performance:
{channels}

Order Status:
{statuses}
"""

cursor.close()
conn.close()

# Ask AI
question = input("Ask your ShopSense business question: ")

response = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "system",
            "content": (
                "You are a professional e-commerce business analyst. "
                "All monetary values are in Indian Rupees (INR). Always use ₹, never $. "
                "Answer using only the supplied ShopSense data. "
                "Give simple explanations and practical business suggestions. "
                "Do not invent numbers or facts."
            )
        },
        {
            "role": "user",
            "content": f"""
            ShopSense Business Data:
            {business_data}

            My Question:
            {question}
            """
        }
    ]
)

print("\nSHOPSense AI BUSINESS INSIGHT\n")
print(response.choices[0].message.content)