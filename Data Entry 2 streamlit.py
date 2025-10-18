import pandas as pd
import streamlit as st
col = int(st.number_input("Enter no of column: "))
dictionary = {}
def dic(i):
    name_c = st.text_input("Enter name of column: ", key=f"word{i}")
    rows = int(st.number_input("Enter no of rows: ",key=f"row{i}"))
    list = []
    for no in range(rows):
        include = st.text_input("Enter word: ", key=f"rd_{no,i}")
        increase = list.append(include)
    add = dictionary.update({name_c : list})
    return add
for i in range(col):
    st.write(dic(i))
table = pd.DataFrame(dictionary)
st.write(table)
tables = table.to_csv(index=None)
add = st.text_input("Enter name")
adds= ".csv"
st.download_button(label="click to download your csv file", data=tables, file_name=f"{add}{adds}", mime="text/csv")

