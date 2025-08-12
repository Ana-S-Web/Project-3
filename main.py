import pandas as pd
import streamlit as st



def main():
    print("Hello from project-3!")
    df = pd.read_csv('Data/df1.csv', index_col=0)
    st.write(df)
    x = st.slider('x')
    st.write(x, 'squared x', x*x)
    st.write("Hello")


if __name__ == "__main__":
    main()
