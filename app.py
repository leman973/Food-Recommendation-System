import streamlit as st
import pickle
import mysql.connector

def get_db_connection():
    conn = mysql.connector.connect(
        host="localhost",         
        user="root",
        password="Lemanamal@67",
        database="dish"           
    )
    return conn

dish = pickle.load(open("dish_list.pkl", 'rb'))
similarity = pickle.load(open("similarity.pkl", 'rb'))
dish_list = dish['name_of_Dish'].values

def save_search(dish_name):
    conn = get_db_connection()
    cursor = conn.cursor()
    query = "INSERT INTO search_history (dish_name) VALUES (%s)"
    cursor.execute(query, (dish_name,))
    conn.commit()
    cursor.close()
    conn.close()

def get_search_history():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT dish_name, search_time FROM search_history ORDER BY search_time DESC LIMIT 10")
    result = cursor.fetchall()
    cursor.close()
    conn.close()
    return result

def clear_search_history():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM search_history")
    conn.commit()
    cursor.close()
    conn.close()

def recommend(dish_name):
    index = dish[dish['name_of_Dish'] == dish_name].index[0]
    distance = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda vector: vector[1])
    recommend_dish = []
    for i in distance[1:6]:
        recommend_dish.append(dish.iloc[i[0]].name_of_Dish)
    return recommend_dish


st.header("Dish Recommendor System 🍽️")
selectvalues = st.selectbox("Select a dish from the dropdown", dish_list)

if st.button("Show Recommend"):
    save_search(selectvalues)  
    dish_name = recommend(selectvalues)

    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.text(dish_name[0])
    with col2:
        st.text(dish_name[1])
    with col3:
        st.text(dish_name[2])
    with col4:
        st.text(dish_name[3])
    with col5:
        st.text(dish_name[4])

if st.button("Show Search History"):
    st.subheader("Recent Searches 📜")
    history = get_search_history()
    for dish, time in history:
        st.write(f"🍴 {dish}  —  🕒 {time.strftime('%Y-%m-%d %H:%M:%S')}")

if st.button("Clear Search History"):
    clear_search_history()
    st.success("Search history cleared!")
