import streamlit as st
from stegano import lsb
from PIL import Image

st.set_page_config(page_title='Hiding pic in another pic')
option = st.sidebar.selectbox('Choose the option', ('Hide pic', 'Reveal pic'))

if option == 'Hide pic':
    cover_pic = st.file_uploader('Upload your cover pic', type=['png'])
    secret_pic = st.file_uploader('Upload your secret pic', type=['png'])

    if cover_pic and secret_pic:
        image = Image.open(cover_pic).convert('RGB')

        secret_image = secret_pic.read()
        decode_image = secret_image.decode('latin-1')

        final = lsb.hide(image, decode_image)
        final.save('./image/final_pic.png')
        st.success('Picture is hidden!')




elif option == 'Reveal pic':

    pic = st.file_uploader('Choose the pic you want to reveal. ', type=['png'])

    if pic:
        image = Image.open(pic)
        if st.button('Extract!'):
            final_pic = lsb.reveal(image)
            if final_pic:
                bite = final_pic.encode('latin-1')
                with open('./image/final_pic3.png', 'wb') as file:
                    file.write(bite)
                
                st.success('Successed!')
                st.image('./image/final_pic3.png')
                with open('./image/final_pic3.png', 'rb') as file:
                    st.download_button(
                        label='Download the pic!',
                        file_name='final.png',
                        mime='image/png',
                        data=file
                    )

    else:
        st.error('You must choose')