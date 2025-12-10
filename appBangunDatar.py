import streamlit as st

#halaman utama
st.title('aplikasi perhitungan luas bangun datar')
st.header('ini buat anak si')

menu = st.sidebar.selectbox('pilih aplikasi',['luas persegi','luas segitiga','luas lingkaran'])

if menu == 'luas persegi':
    st.write('ini halaman untuk menghitung luas persegi')
    st.markdown(':red[luas persegi panjang]')
    st.image('https://1.bp.blogspot.com/-ZZm3pP6Vg4c/XpK6_-IfwBI/AAAAAAAAA-g/TRYexY2KkHAh_Taky3oQT-ecRSm_2LvhACLcBGAsYHQ/s1600/Bentuk%2BPersegi%2BPanjang.jpg', caption='gambar persegi')
    sisi = st.number_input('silahkan masukkan sisi',min_value=0)
    if st.button('hitung'):
        luas = sisi*sisi
        st.write(f'luas persegi adalah{luas}')

elif menu == 'luas segitiga':
    st.write('ini halaman untuk menghitung luas segitiga')
    st.markdown(':red[luas segitiga]')
    st.image('https://www.sinmat.my.id/header/luas-segitiga-trigonometri.jpg', caption='gambar persegi')
    sisi = st.number_input('silahkan masukkan sisi',min_value=0)
    

    