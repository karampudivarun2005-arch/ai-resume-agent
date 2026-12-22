import streamlit as st
st.title('AI Resume Agent')
resume = st.file_uploader('Upload resume PDF', type='pdf')
job = st.text_area('Job description')
if st.button('Analyze'):
    if resume and job:
        st.success('Resume uploaded. Job description received.')
        st.write('Add your own AI key to enable advanced analysis.')
    else:
        st.warning('Upload resume and enter job description.')
