import streamlit as st
import pandas as pd
import mysql.connector

# ---------------- DB CONNECTION ----------------
conn = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="Aravinth@2431",   
    database="uber_data"
)

# ---------------- PAGE SELECT ----------------
page = st.selectbox("Select Page", ["Dashboard", "Q&A"])

# ---------------- DASHBOARD ----------------
if page == "Dashboard":

    st.title("📊 Uber Restaurant Dashboard")

    option = st.selectbox(
        "Choose Analysis",
        ("Restaurant Type", "Online Order", "Table Booking")
    )

    if option == "Restaurant Type":
        query = """
        SELECT listed_in_type, COUNT(*) as count 
        FROM uber_ak 
        GROUP BY listed_in_type
        """

    elif option == "Online Order":
        query = """
        SELECT online_order, COUNT(*) as count 
        FROM uber_ak 
        GROUP BY online_order
        """

    elif option == "Table Booking":
        query = """
        SELECT book_table, COUNT(*) as count 
        FROM uber_ak 
        GROUP BY book_table
        """

    df = pd.read_sql(query, conn)
    st.dataframe(df)

# ---------------- Q&A ----------------
elif page == "Q&A":

    st.title("❓ Business Q&A")

    question = st.selectbox(
        "Select Question",
        (
            "Top locations by rating",
            "Most restaurants by location",
            "Online order impact",
            "Table booking impact",
            "Price segmentation",
            "Top restaurants by rating",
            "Top restaurants by votes",
            "Most common cuisines",
            "Best cuisines",
            "Premium locations"
        )
    )

    if question == "Top locations by rating":
        query = """
        SELECT location, AVG(rate) as avg_rating 
        FROM uber_ak 
        GROUP BY location 
        ORDER BY avg_rating DESC
        """

    elif question == "Most restaurants by location":
        query = """
        SELECT location, COUNT(*) as count 
        FROM uber_ak 
        GROUP BY location 
        ORDER BY count DESC
        """

    elif question == "Online order impact":
        query = """
        SELECT online_order, AVG(rate) as avg_rating 
        FROM uber_ak 
        GROUP BY online_order
        """

    elif question == "Table booking impact":
        query = """
        SELECT book_table, AVG(rate) as avg_rating 
        FROM uber_ak 
        GROUP BY book_table
        """

    elif question == "Price segmentation":
        query = """
        SELECT 
        CASE 
            WHEN approx_cost < 300 THEN 'Low'
            WHEN approx_cost BETWEEN 300 AND 700 THEN 'Mid'
            ELSE 'Premium'
        END as price_range,
        AVG(rate) as avg_rating
        FROM uber_ak
        GROUP BY price_range
        """

    elif question == "Top restaurants by rating":
        query = """
        SELECT name, rate 
        FROM uber_ak 
        ORDER BY rate DESC 
        LIMIT 10
        """

    elif question == "Top restaurants by votes":
        query = """
        SELECT name, votes 
        FROM uber_ak 
        ORDER BY votes DESC 
        LIMIT 10
        """

    elif question == "Most common cuisines":
        query = """
        SELECT cuisines, COUNT(*) as count 
        FROM uber_ak 
        GROUP BY cuisines 
        ORDER BY count DESC
        """

    elif question == "Best cuisines":
        query = """
        SELECT cuisines, AVG(rate) as avg_rating 
        FROM uber_ak 
        GROUP BY cuisines 
        ORDER BY avg_rating DESC
        """

    elif question == "Premium locations":
        query = """
        SELECT location, AVG(rate) as rating, AVG(approx_cost) as cost
        FROM uber_ak
        GROUP BY location
        ORDER BY rating DESC
        """

    df = pd.read_sql(query, conn)
    st.dataframe(df)