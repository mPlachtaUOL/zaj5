import sqlite3
import pandas as pd
import streamlit as st
from datetime import datetime


conn = sqlite3.connect('sales.db')
cursor = conn.cursor()

df = pd.read_sql_query('SELECT * FROM sales', conn)

last_id = (df.tail(1)['id']+1).to_string(index=False)

def insert_into_table(last_id, prd, qty, prc):
    cursor.execute("INSERT INTO sales VALUES (?,?,?,?,?)", (last_id, prd, qty, prc, (datetime.now().strftime('%Y-%m-%d'))))
    conn.commit()

with st.form('Add transaction'):
    st.header('Add new transaction')
    product = st.selectbox('Product', ['Laptop', 'Monitor', 'Mouse', 'Keyboard'])
    quantity = st.number_input('Quantity', format='%i', min_value=1)
    price = st.number_input('Price', format='%0.2f', min_value=0.01)

    submit = st.form_submit_button('Submit')

if submit:
    if product and quantity and price:
        insert_into_table(last_id, product, quantity, price)
        st.rerun()
    else:
        st.error('Record not added - make sure that none of the input boxes are empty!')

filter_product = st.selectbox('Choose product to filter by', ['All', 'Laptop', 'Monitor', 'Mouse', 'Keyboard'])

df_filtered = df

if not filter_product == 'All':
    df_filtered = df[df['product'] == filter_product]
else:
    df_filtered = df

st.dataframe(df_filtered, hide_index=True)

cash_by_date = {}
for index, row in df.iterrows():
    if row['date'] in cash_by_date:
        cash_by_date[row['date']] += row['price']*row['quantity']
    else:
        cash_by_date[row['date']] = row['price']*row['quantity']

st.header('Daily earnings')
st.line_chart(cash_by_date, x_label='Day', y_label='Earnings')

product_by_quantity = {}
for index, row in df.iterrows():
    if row['product'] in product_by_quantity:
        product_by_quantity[row['product']] += row['quantity']
    else:
        product_by_quantity[row['product']] = row['quantity']

st.header('Quantity of each sold product')
st.bar_chart(product_by_quantity, x_label='Product', y_label='Quantity')
