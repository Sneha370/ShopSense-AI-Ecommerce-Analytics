# ShopSense AI – Intelligent E-Commerce Analytics

## Project Overview
ShopSense AI is an AI-powered e-commerce analytics project designed to analyze sales performance, customer purchasing behaviour, order trends, and product returns.

It combines SQL, Python, Excel, Power BI, and Generative AI to transform business data into meaningful insights and actionable recommendations.

## Key Features
- E-commerce sales and business analysis using SQL
- Data cleaning and validation using Python
- Interactive Excel dashboard
- Power BI business intelligence dashboard
- AI-powered business insights using Groq API
- Interactive web application built with Streamlit
- MySQL database integration

## Technology Stack
- Python
- MySQL
- SQL
- Excel
- Power BI
- Streamlit
- Groq API

## AI Business Insights
Users can ask business-related questions, such as:
- Which sales channel generates the highest revenue?
- Which order status needs business attention?
- What business improvements can be recommended?

The AI analyzes the supplied business metrics and generates insights and recommendations.

## Project Structure
- `app.py` – Streamlit web application
- `business_insights.py` – AI business analysis script
- `.gitignore` – Protects sensitive files

## How to Run
1. Install the required Python packages:
   `pip install streamlit groq mysql-connector-python pandas python-dotenv`
2. Configure your `.env` file with your Groq API key and MySQL password.
3. Start the application:
   `python -m streamlit run app.py`

## Security
API keys and database credentials are stored in `.env` and must never be committed to GitHub.

## Project Status
AI integration and interactive Streamlit application successfully tested.

**Developed as a Data Analytics portfolio project.**
