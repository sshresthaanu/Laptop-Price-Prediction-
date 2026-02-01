import streamlit as st 
import pandas as pd
import pickle
import sklearn

st.title("Laptop Price Prediction!")
st.image("https://miro.medium.com/v2/resize:fit:1400/1*ejs8uD5aFnJaiDLwOO-khQ.jpeg")

# loading pickle file
dbfile = open('LinearRegression(laptop).pickle', 'rb')
model = pickle.load(dbfile)


ram_gb = st.number_input("Enter ram in gb", 4, 64)
storage_gb = st.number_input("Enter storage capacity in gb", 256, 2048)
screen_size_inch = st.number_input("Enter screen sizi in inch", min_value= 11.0, max_value= 18.0,format="%.2f") 
weight_kg = st.number_input("Enter weight in kg", min_value = 1.0, max_value = 4.0, format = "%.2f")
brand = st.selectbox("Brand",['Acer', 'Apple', 'Asus', 'Dell','HP', 'Lenovo', 'MSI'])
processor = st.selectbox("Processer", ['Ryzen 3', 'Ryzen 5', 'Ryzen 7', 'i3', 'i5', 'i7','i9'])
gpu_type =  st.selectbox("GPU Type", ['MD Radeon', 'Integrated', 'NVIDIA GTX', 'NVIDIA RTX'])



if brand == "Acer": 
    b = 1; m = 0; p = 0; d = 0; g = 0; n = 0; q = 0
elif brand == "Apple":
    b = 0; m = 1; p = 0; d = 0; g = 0; n = 0; q = 0
elif brand == "Asus":
    b = 0; m = 0; p = 1; d = 0; g = 0; n = 0; q = 0
elif brand == "Dell":
    b = 0; m = 0; p = 0; d = 1; g = 0; n = 0; q = 0
elif brand == "HP":
    b = 0; m = 0; p = 0; d = 0; g = 1; n = 0; q = 0
elif brand == "Lenovo":
    b = 0; m = 0; p = 0; d = 0; g = 0; n = 1; q = 0
else:
    b = 0; m = 0; p = 0; d = 0; g = 0; n = 0; q = 1

if processor == "Ryzen 3":
    l = 1; s = 0; t = 0; u = 0; v = 0; w = 0; y = 0
elif processor == "Ryzen 5":
    l = 0; s = 1; t = 0; u = 0; v = 0; w = 0; y = 0 
elif processor == "Ryzen 7":
    l = 0; s = 0; t = 1; u = 0; v = 0; w = 0; y = 0
elif processor == "i3":
    l = 0; s = 0; t = 0; u = 1; v = 0; w = 0; y = 0
elif processor == "i5":
    l = 0; s = 0; t = 0; u = 0; v = 1; w = 0; y = 0
elif processor == "i7":
    l = 0; s = 0; t = 0; u = 0; v = 0; w = 1; y = 0
else:
    l = 0; s = 0; t = 0; u = 0; v = 0; w = 0; y = 1

if gpu_type == "AMD Radeon":
    c = 1; f = 0; h = 0; j = 0
elif gpu_type == "Integrated":
    c = 0; f = 1; h = 0; j = 0
elif gpu_type == "NVIDIA GTX":
    c = 0; f = 0; h = 1; j = 0
else:
    c = 0; f = 0; h = 0; j = 1

if st.button("Submit"):
    df = pd.DataFrame({
        'ram_gb':[ram_gb],
        'storage_gb':[storage_gb],
        'screen_size_inch':[screen_size_inch],
        'weight_kg': [weight_kg],
        'Acer':[b],
        'Apple':[m],
        'Asus':[p],
        'Dell':[d],
        'HP':[g],
        'Lenovo':[n],
        'MSI':[q],
        'Ryzen 3':[l],
        'Ryzen 5':[s],
        'Ryzen 7':[t],
        'i3':[u],
        'i5':[v],
        'i7':[w],
        'i9':[y],
        'AMD Radeon':[c],
        'Integrated':[f],
        'NVIDIA GTX':[h],
        'NVIDIA RTX':[j]  
        
    })
    result = model.predict(df)
    st.dataframe(df)
    st.write("Laptop price should be USD", result)

