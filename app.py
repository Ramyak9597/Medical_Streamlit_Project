
import streamlit as st
import pandas as pd
from io import BytesIO
import matplotlib.pyplot as plt
import sqlite3


# Title
st.title("Medical Data Analysis Project")
st.write("Hospital Patient Data Cleaning, Visualization and Database Storage")



# Read Excel File


df = pd.read_excel(
    "Hospital_Dataset_2000Rows_20Columns_Nulls_Duplicates.xlsx"
)



# Display Original Data


st.subheader("Patient Data")

st.dataframe(df)

# -----------------------------
# Hospital Summary Dashboard
# -----------------------------

st.subheader("Hospital Summary")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Patients",
        df.shape[0]
    )

with col2:
    st.metric(
        "Total Diseases",
        df["Disease"].nunique()
    )

with col3:
    st.metric(
        "Total Departments",
        df["Department"].nunique()
    )



# Dataset Information


st.subheader("Dataset Information")

col1, col2 = st.columns(2)

with col1:
    st.metric("Total Rows", df.shape[0])

with col2:
    st.metric("Total Columns", df.shape[1])



# Missing Values Analysis


st.subheader("Missing Values")

null_values = df.isnull().sum()

st.dataframe(null_values[null_values > 0])



# Duplicate Records


st.subheader("Duplicate Records")

duplicates = df.duplicated().sum()

st.write("Number of Duplicate Rows:", duplicates)


# Data Cleaning


st.subheader("Data Cleaning")


# Remove duplicates
df_cleaned = df.drop_duplicates()


# Fill missing values
for column in df_cleaned.columns:

    if df_cleaned[column].dtype == "object":

        df_cleaned[column] = df_cleaned[column].fillna("Unknown")

    else:

        df_cleaned[column] = df_cleaned[column].fillna(
            df_cleaned[column].mean()
        )


st.success("Data Cleaning Completed Successfully!")


st.write("Rows Before Cleaning:", df.shape[0])

st.write("Rows After Cleaning:", df_cleaned.shape[0])


st.subheader("Cleaned Data")

st.dataframe(df_cleaned)




# Download Cleaned Excel File


output = BytesIO()


df_cleaned.to_excel(
    output,
    index=False,
    engine="openpyxl"
)


output.seek(0)


st.download_button(
    label="Download Cleaned Excel File",
    data=output,
    file_name="Medical_Data_Cleaned.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
)




# Data Visualization


st.subheader("Medical Data Visualization")


# Disease Analysis

st.write("Disease-wise Patient Count")


disease_count = df_cleaned["Disease"].value_counts()


fig, ax = plt.subplots()

ax.bar(
    disease_count.index,
    disease_count.values
)

plt.xticks(rotation=45)

st.pyplot(fig)



# Department Analysis

st.write("Department-wise Patient Count")


department_count = df_cleaned["Department"].value_counts()


fig, ax = plt.subplots()

ax.bar(
    department_count.index,
    department_count.values
)

plt.xticks(rotation=45)

st.pyplot(fig)



# Payment Status Analysis

st.write("Payment Status Analysis")


payment_count = df_cleaned["Payment_Status"].value_counts()


fig, ax = plt.subplots()

ax.bar(
    payment_count.index,
    payment_count.values
)

plt.xticks(rotation=45)

st.pyplot(fig)



# Gender Distribution

st.subheader("Gender Distribution")


gender_count = df_cleaned["Gender"].value_counts()


fig, ax = plt.subplots()


ax.pie(
    gender_count.values,
    labels=gender_count.index,
    autopct="%1.1f%%"
)


ax.set_title("Patient Gender Distribution")


st.pyplot(fig)




# Store Data in SQLite


conn = sqlite3.connect("Medical_Data.db")


df_cleaned.to_sql(
    "Patient_Data",
    conn,
    if_exists="replace",
    index=False
)


conn.close()


st.success("Cleaned data stored successfully in SQLite Database!")




# Display SQLite Data in Streamlit


st.subheader("SQLite Database Data")


conn = sqlite3.connect("Medical_Data.db")


db_data = pd.read_sql(
    "SELECT * FROM Patient_Data",
    conn
)


conn.close()


st.dataframe(db_data)

