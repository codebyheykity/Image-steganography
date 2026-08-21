import streamlit as st
from PIL import Image
from stegano import lsb


st.set_page_config(page_title='Hiding a text in a pic')
option = st.sidebar.selectbox('Choose the option', ('Hide text', 'Reveal text'))

if option == 'Hide text':
    pic = st.file_uploader('Choose a photo.', type=['png', 'jpg', 'jpeg'])
    text = st.text_area('Send the text you want to hide.')

    if pic and text:
        image = Image.open(pic)
        final_pic = lsb.hide(image, text)
        final_pic.save('./image/final_pic.png')
        st.success('New image saved!')

        with open('./image/final_pic.png', 'rb') as file:
            st.download_button(
                label='Save new pic',
                file_name='final.png',
                mime='image/png',
                data=file
            )


elif option == 'Reveal text':
    pic = st.file_uploader('Upload the pic with hidden text.', type=['png'])
    if pic:
        image = Image.open(pic)
        final_text = lsb.reveal(image)
        st.write(final_text)
        st.success('Pic revealed!')

    else:
        st.error('Upload the pic correctly!')

