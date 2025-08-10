import pandas as pd

df = pd.read_csv('customers-100.csv')
print(df.head())

df.drop_duplicates(inplace=True)
df.fillna('', inplace=True)  # Replace missing values with empty strings
if 'Subscription Date' in df.columns:
    df['Subscription Date'] = pd.to_datetime(df['Subscription Date'], errors='coerce')



import psycopg2
from psycopg2 import OperationalError

try:
    # Try to connect to PostgreSQL
    conn = psycopg2.connect(
        dbname='postgres',
        user='postgres',
        password='postdb02',
        host='localhost',
        port='5432'
    )
    print("✅ Connection to PostgreSQL successful!")

    # Create a cursor to run SQL queries
    cur = conn.cursor()

    # Run a simple query to check server info
    cur.execute("SELECT version();")
    version = cur.fetchone()
    print("PostgreSQL server version:", version)

    # Close the cursor and connection
    cur.close()
    conn.close()

except OperationalError as e:
    print("❌ The error occurred while connecting:", e)

import psycopg2

conn = psycopg2.connect(
    dbname='postgres',
    user='postgres',
    password='postdb02',
    host='localhost',
    port='5432'
)
cur = conn.cursor()

for _, row in df.iterrows():
    cur.execute(
        """
        INSERT INTO customers (customer_id, first_name, last_name, company, city, country, phone, email, subscription_date)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """,
        (
            row['Customer Id'],
            row['First Name'],
            row['Last Name'],
            row['Company'],
            row['City'],
            row['Country'],
            row['Phone 1'],
            row['Email'],
            row.get('Subscription Date', None)
        )
    )
conn.commit()
cur.close()
conn.close()
print("✅ Data loaded to PostgreSQL successfully!")


