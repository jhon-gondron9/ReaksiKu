import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="ReaksiKu | Organic Reaction Explorer", page_icon="⚗️", layout="wide")

# High-contrast theme: readable text on every widget and dropdown.
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
:root { color-scheme: light; }
html, body, [class*="css"] { font-family: Inter, sans-serif !important; }
.stApp { background:#F3F6FA; color:#172536; }
[data-testid="stAppViewContainer"] { background:#F3F6FA; }
[data-testid="stHeader"] { background:rgba(243,246,250,.95); }
[data-testid="stSidebar"] { background:#102B43; }
[data-testid="stSidebar"] * { color:#F7FAFC !important; }
[data-testid="stSidebar"] [data-testid="stRadio"] label { color:#F7FAFC !important; }
h1,h2,h3,h4,h5,p,li,label,.stMarkdown,.stText { color:#172536; }
.hero {background:linear-gradient(120deg,#102D46,#176B87);padding:1.8rem 2rem;border-radius:18px;color:white;margin-bottom:1.2rem}
.hero h1 {color:#FFFFFF !important;margin:0;font-size:2.35rem}
.hero p {color:#EAF6FC !important;margin:.35rem 0 0}
.panel {background:#FFFFFF;border:1px solid #D5E0EA;border-radius:14px;padding:1rem 1.1rem;margin:.4rem 0}
.panel b,.panel h3 {color:#123B56 !important}
.smallcap {color:#405B70 !important;font-size:.88rem}
.kicker {color:#087E8B;font-weight:800;font-size:.75rem;letter-spacing:.08em}
div[data-baseweb="select"] > div {background:#FFFFFF !important;border:1px solid #7B8FA1 !important;color:#172536 !important}
div[data-baseweb="select"] span, div[data-baseweb="select"] input {color:#172536 !important;-webkit-text-fill-color:#172536 !important}
div[data-baseweb="popover"], ul[role="listbox"], li[role="option"] {background:#FFFFFF !important;color:#172536 !important}
li[role="option"] * {color:#172536 !important}
[data-testid="stSelectbox"] label, [data-testid="stRadio"] label, [data-testid="stCheckbox"] label {color:#172536 !important;font-weight:600}
[data-testid="stTextInput"] input, [data-testid="stNumberInput"] input {color:#172536 !important;background:#FFFFFF !important}
/* Notifikasi Streamlit: warna latar dan teks ditetapkan eksplisit per jenis */
[data-testid="stAlert"] {
    background:#FFFFFF !important;
    border:1px solid #A9BBCB !important;
    border-radius:12px !important;
}
[data-testid="stAlert"] div,
[data-testid="stAlert"] span,
[data-testid="stAlert"] p,
[data-testid="stAlert"] li,
[data-testid="stAlert"] strong,
[data-testid="stAlert"] a,
[data-testid="stAlert"] [data-testid="stMarkdownContainer"],
[data-testid="stAlert"] [data-testid="stMarkdownContainer"] * {
    color:#172536 !important;
    -webkit-text-fill-color:#172536 !important;
    opacity:1 !important;
}
[data-testid="stAlert"] svg {color:#176B87 !important;fill:#176B87 !important}
[data-testid="stAlert"]:has(svg[aria-label="Warning"]) {
    background:#FFF6E5 !important;border-color:#D6A53C !important;
}
[data-testid="stAlert"]:has(svg[aria-label="Info"]) {
    background:#EAF3FC !important;border-color:#8BB5DD !important;
}
[data-testid="stAlert"]:has(svg[aria-label="Success"]) {
    background:#EAF7EF !important;border-color:#7AB895 !important;
}
[data-testid="stAlert"]:has(svg[aria-label="Error"]) {
    background:#FDECEC !important;border-color:#E29A9A !important;
}

/* Dropdown dan pilihan: jangan gunakan bidang gelap dengan teks gelap */
div[data-baseweb="select"] > div,
div[data-baseweb="select"] input,
div[data-baseweb="select"] [role="combobox"] {
    background:#FFFFFF !important;
    color:#172536 !important;
    -webkit-text-fill-color:#172536 !important;
}
div[data-baseweb="select"] svg {fill:#405B70 !important;color:#405B70 !important}
div[data-baseweb="popover"],
div[data-baseweb="popover"] ul,
div[data-baseweb="popover"] li,
ul[role="listbox"],
li[role="option"] {
    background:#FFFFFF !important;
    color:#172536 !important;
}
li[role="option"] *,
div[data-baseweb="popover"] * {
    color:#172536 !important;
    -webkit-text-fill-color:#172536 !important;
}

/* Panel hasil eksplorasi dengan kontras tinggi */
.reaction-equation {
    background:#E8F4EE !important;
    color:#123B2B !important;
    border:1px solid #83B99A;
    border-left:6px solid #218653;
    border-radius:12px;
    padding:1.1rem 1.25rem;
    font-size:1.12rem;
    font-weight:700;
    line-height:1.7;
    overflow-wrap:anywhere;
}
.reaction-explanation {
    background:#EAF3FC !important;
    color:#17364E !important;
    border:1px solid #8BB5DD;
    border-left:6px solid #2878B8;
    border-radius:12px;
    padding:1rem 1.2rem;
    line-height:1.7;
}
.reaction-equation *,.reaction-explanation * {
    color:inherit !important;
    -webkit-text-fill-color:inherit !important;
}

/* Banner informasi dan peringatan: gunakan kelas khusus, bukan warna default Streamlit */
.notice-warning, .notice-info {
    display:block;
    width:100%;
    box-sizing:border-box;
    padding:1rem 1.2rem;
    margin:.7rem 0 1rem;
    border-radius:12px;
    font-size:1rem;
    line-height:1.65;
    font-weight:500;
    opacity:1 !important;
}
.notice-warning {
    background:#FFF4D6 !important;
    color:#553B08 !important;
    border:1px solid #E2B84F !important;
    border-left:6px solid #C58A12 !important;
}
.notice-info {
    background:#E7F1FB !important;
    color:#173B5C !important;
    border:1px solid #91B7D8 !important;
    border-left:6px solid #2878B8 !important;
}
.notice-warning *, .notice-info * {
    color:inherit !important;
    -webkit-text-fill-color:inherit !important;
    opacity:1 !important;
}
/* Kartu umpan balik kuis: warna teks dan latar dibuat berpasangan */
.quiz-feedback {
    display:block; width:100%; box-sizing:border-box;
    padding: .95rem 1.15rem; margin:.55rem 0;
    border-radius:12px; border:1px solid transparent;
    font-size: .98rem; line-height:1.65; font-weight:500;
    color:#172536 !important; opacity:1 !important;
}
.quiz-feedback * { color:inherit !important; -webkit-text-fill-color:inherit !important; opacity:1 !important; }
.quiz-pending { background:#F0F3F6 !important; color:#334155 !important; border-color:#CBD5E1 !important; border-left:6px solid #64748B !important; }
.quiz-correct { background:#E8F6ED !important; color:#14532D !important; border-color:#86C79B !important; border-left:6px solid #218653 !important; }
.quiz-wrong { background:#FDECEC !important; color:#7F1D1D !important; border-color:#E7A0A0 !important; border-left:6px solid #C43D3D !important; }
.quiz-score { background:#EAF3FC !important; color:#173B5C !important; border:1px solid #91B7D8 !important; border-radius:12px; padding:1rem 1.15rem; font-weight:700; font-size:1.1rem; }
.quiz-score * { color:inherit !important; -webkit-text-fill-color:inherit !important; }
/* Pengaman notifikasi bawaan Streamlit di bagian lain aplikasi */
[data-testid="stAlert"] p, [data-testid="stAlert"] span,
[data-testid="stAlert"] strong, [data-testid="stAlert"] [data-testid="stMarkdownContainer"],
[data-testid="stAlert"] [data-testid="stMarkdownContainer"] * {
    color:#172536 !important; -webkit-text-fill-color:#172536 !important; opacity:1 !important;
}

.stTabs [data-baseweb="tab"] {color:#17364E !important;font-weight:700}
.stTabs [aria-selected="true"] {color:#087E8B !important}
div.stButton > button, div.stDownloadButton > button {border-radius:10px;font-weight:700}
[data-testid="stMetric"] {background:#FFFFFF;border:1px solid #D5E0EA;border-radius:12px}
[data-testid="stDataFrame"] {background:#FFFFFF}
hr {border-color:#D5E0EA}
</style>
""", unsafe_allow_html=True)

# Detailed learning material
MATERIALS = {
"Substitusi": {
"intro":"Reaksi substitusi adalah reaksi ketika satu atom atau gugus atom dalam molekul digantikan oleh atom atau gugus atom lain.",
"principle":"Pada senyawa organik, substitusi sering terjadi pada alkil halida. Ikatan antara karbon dan gugus pergi diputus, lalu terbentuk ikatan baru antara karbon dan nukleofil.",
"types":[("SN1","Mekanisme dua tahap. Gugus pergi lepas lebih dahulu membentuk karbokation, kemudian nukleofil menyerang. Laju reaksi terutama dipengaruhi konsentrasi substrat. Substrat yang mampu menstabilkan karbokation lebih mendukung jalur ini."),("SN2","Mekanisme satu tahap. Nukleofil menyerang dari sisi berlawanan gugus pergi ketika ikatan baru terbentuk dan ikatan lama terputus. Laju dipengaruhi konsentrasi substrat dan nukleofil; hambatan sterik dapat menghambat reaksi.")],
"factors":["Struktur substrat dan kestabilan karbokation (SN1).","Kekuatan, konsentrasi, dan ukuran nukleofil.","Kemampuan gugus pergi.","Jenis pelarut dan hambatan sterik."],
"examples":[("Hidrolisis 2-bromopropana","(CH₃)₂CHBr + OH⁻ → (CH₃)₂CHOH + Br⁻","Produk: 2-propanol. Gugus Br digantikan oleh OH."),("Substitusi kloroetana","CH₃CH₂Cl + OH⁻ → CH₃CH₂OH + Cl⁻","Produk: etanol. Ion OH⁻ menggantikan Cl.")],
"uses":["Sintesis alkohol, eter, dan senyawa organik lain.","Pembentukan bahan antara dalam industri kimia dan farmasi."]},
"Adisi":{
"intro":"Reaksi adisi adalah penambahan atom atau gugus atom pada molekul tak jenuh sehingga ikatan rangkap berkurang atau berubah menjadi ikatan tunggal.",
"principle":"Reaksi umum terjadi pada alkena dan alkuna. Bagian ikatan π bereaksi dengan pereaksi, lalu bagian-bagian pereaksi terikat pada atom yang sebelumnya berikatan rangkap. Adisi nukleofilik juga umum terjadi pada gugus karbonil.",
"types":[("Adisi elektrofilik pada alkena","Ikatan π yang kaya elektron berinteraksi dengan elektrofil. Tahap berikutnya melibatkan nukleofil sehingga terbentuk ikatan baru."),("Adisi nukleofilik pada karbonil","Nukleofil menyerang karbon karbonil yang bersifat elektrofilik. Elektron π pada C=O bergeser ke oksigen, lalu intermediat dapat mengalami protonasi."),("Hidrogenasi","Hidrogen ditambahkan pada ikatan rangkap, umumnya dengan bantuan katalis, sehingga senyawa menjadi lebih jenuh.")],
"factors":["Struktur dan tingkat substitusi ikatan rangkap atau karbonil.","Jenis pereaksi, nukleofil, dan elektrofil.","Katalis, pelarut, suhu, dan kondisi reaksi."],
"examples":[("Hidrogenasi etena","CH₂=CH₂ + H₂ → CH₃–CH₃","Produk: etana; ikatan rangkap C=C menjadi ikatan tunggal."),("Hidrasi etena","CH₂=CH₂ + H₂O → CH₃CH₂OH","Produk: etanol pada kondisi dan katalis yang sesuai."),("Adisi HBr pada propena","CH₃CH=CH₂ + HBr → CH₃CHBrCH₃ (produk utama)","Dalam kondisi ionik biasa, orientasi umumnya mengikuti Markovnikov.")],
"uses":["Hidrogenasi minyak nabati dalam pengolahan pangan.","Pembuatan alkohol dan bahan baku polimer.","Sintesis senyawa organik dari alkena dan alkuna."]},
"Redoks":{
"intro":"Reaksi redoks melibatkan perubahan bilangan oksidasi. Oksidasi adalah kenaikan bilangan oksidasi atau pelepasan elektron, sedangkan reduksi adalah penurunan bilangan oksidasi atau penerimaan elektron.",
"principle":"Oksidasi dan reduksi selalu berlangsung bersamaan. Dalam kimia organik, perubahan dapat dikenali dari perubahan ikatan karbon terhadap oksigen, hidrogen, atau atom elektronegatif lainnya.",
"types":[("Oksidasi alkohol","Alkohol primer dapat dioksidasi menjadi aldehida dan selanjutnya asam karboksilat, bergantung pada oksidator dan kondisi. Alkohol sekunder umumnya menjadi keton. Alkohol tersier tidak mudah dioksidasi tanpa pemutusan ikatan C–C."),("Reduksi karbonil","Aldehida dapat direduksi menjadi alkohol primer, sedangkan keton menjadi alkohol sekunder.")],
"factors":["Jenis dan selektivitas oksidator atau reduktor.","Struktur gugus fungsi.","Pelarut, suhu, pH, dan waktu reaksi.","Kondisi reaksi serta kemungkinan reaksi samping."],
"examples":[("Oksidasi alkohol sekunder","(CH₃)₂CHOH + [O] → (CH₃)₂CO + H₂O","Produk: propanon (aseton). Alkohol sekunder berubah menjadi keton."),("Oksidasi alkohol primer","CH₃CH₂OH + [O] → CH₃CHO + H₂O","Produk awal: etanal; oksidasi lebih lanjut dapat menghasilkan asam etanoat."),("Reduksi aldehida","CH₃CHO + 2[H] → CH₃CH₂OH","Produk: etanol. Gugus aldehida berubah menjadi alkohol primer."),("Reduksi keton","CH₃COCH₃ + 2[H] → CH₃CHOHCH₃","Produk: 2-propanol, yaitu alkohol sekunder.")],
"uses":["Sintesis alkohol, aldehida, keton, dan asam karboksilat.","Proses metabolisme dan transformasi senyawa organik.","Pengolahan bahan kimia dan bahan pangan."]},
"Eliminasi":{
"intro":"Reaksi eliminasi adalah pelepasan dua atom atau gugus dari suatu molekul yang umumnya menghasilkan ikatan rangkap.",
"principle":"Eliminasi sering terjadi pada haloalkana atau alkohol. Pelepasan gugus dari atom karbon yang berdekatan dapat membentuk ikatan π sehingga produk menjadi lebih tak jenuh.",
"types":[("E1","Berlangsung melalui dua tahap. Gugus pergi lepas terlebih dahulu membentuk karbokation, kemudian basa mengambil proton dari karbon beta sehingga terbentuk alkena."),("E2","Berlangsung dalam satu tahap. Basa mengambil proton beta ketika gugus pergi lepas secara serentak dan ikatan rangkap terbentuk. Orientasi antiperiplanar dapat berpengaruh.")],
"factors":["Struktur substrat dan kestabilan karbokation (E1).","Kekuatan, ukuran, dan konsentrasi basa.","Kemampuan gugus pergi.","Pelarut, suhu, dan geometri molekul."],
"examples":[("Dehidrohalogenasi bromoetana","CH₃CH₂Br + KOH(alkohol) → CH₂=CH₂ + KBr + H₂O","Produk: etena melalui pelepasan HBr."),("Dehidrasi etanol","CH₃CH₂OH → CH₂=CH₂ + H₂O","Produk: etena melalui pelepasan air pada kondisi asam dan pemanasan yang sesuai.")],
"uses":["Pembuatan alkena sebagai bahan baku polimer.","Tahap penting dalam sintesis senyawa organik.","Pembentukan ikatan rangkap untuk reaksi lanjutan."]}
}

# Compound-level educational reaction explorer. Product is tied to a defined example, not guessed from arbitrary text.
EXPLORER = {
"Substitusi": {
"2-bromopropana (alkil halida sekunder)": {
"subtype":"Substitusi nukleofilik","reagents":{"Ion hidroksida (OH⁻)":"(CH₃)₂CHBr + OH⁻ → (CH₃)₂CHOH + Br⁻","Air (H₂O)":"(CH₃)₂CHBr + H₂O → (CH₃)₂CHOH + HBr"},
"product":"2-propanol (isopropanol)","mechanism":"Gugus Br bertindak sebagai gugus pergi. Gugus OH menggantikannya pada atom karbon yang sama. Untuk substrat sekunder, jalur SN1 atau SN2 dipengaruhi kekuatan nukleofil, pelarut, dan kondisi; pilihan ini merupakan penyederhanaan pembelajaran."},
"kloroetana (alkil halida primer)": {
"subtype":"Substitusi nukleofilik (umumnya SN2)","reagents":{"Ion hidroksida (OH⁻)":"CH₃CH₂Cl + OH⁻ → CH₃CH₂OH + Cl⁻"},
"product":"Etanol","mechanism":"OH⁻ menyerang karbon yang terikat pada Cl dari sisi berlawanan gugus pergi. Ikatan C–O terbentuk saat ikatan C–Cl terputus."}},
"Adisi":{
"etena (alkena)":{"subtype":"Adisi pada ikatan rangkap","reagents":{"Hidrogen (H₂)":"CH₂=CH₂ + H₂ → CH₃CH₃","Air (H₂O)":"CH₂=CH₂ + H₂O → CH₃CH₂OH"},
"product":"Etana (dengan H₂) atau etanol (dengan H₂O)","mechanism":"Ikatan π pada C=C digunakan dalam pembentukan ikatan baru. Pada hidrogenasi, dua atom H ditambahkan; pada hidrasi, unsur H dan OH ditambahkan pada dua karbon bekas ikatan rangkap."},
"propena (alkena tidak simetris)":{"subtype":"Adisi elektrofilik","reagents":{"Hidrogen bromida (HBr)":"CH₃CH=CH₂ + HBr → CH₃CHBrCH₃ (produk utama)"},
"product":"2-bromopropana sebagai produk utama pada kondisi ionik biasa","mechanism":"Ikatan π berinteraksi dengan H⁺ dari HBr dan menghasilkan intermediat yang lebih stabil. Br⁻ kemudian membentuk ikatan C–Br. Orientasi ini mengikuti aturan Markovnikov pada kondisi yang dinyatakan."},
"etanal (aldehida)":{"subtype":"Adisi nukleofilik pada karbonil","reagents":{"Nukleofil hidrogen (model reduksi)":"CH₃CHO + 2[H] → CH₃CH₂OH"},
"product":"Etanol untuk contoh reduksi karbonil","mechanism":"Dalam contoh reduksi, karbon karbonil menerima ekuivalen hidrogen dan ikatan C=O berubah menjadi C–O pada produk alkohol setelah protonasi."}},
"Redoks":{
"etanol (alkohol primer)":{"subtype":"Oksidasi alkohol primer","reagents":{"Oksidasi terkontrol":"CH₃CH₂OH + [O] → CH₃CHO + H₂O","Oksidasi lebih lanjut":"CH₃CH₂OH + 2[O] → CH₃COOH + H₂O"},
"product":"Etanal pada oksidasi terkontrol; asam etanoat pada oksidasi lebih lanjut","mechanism":"Karbon yang mengikat gugus –OH mengalami kenaikan tingkat oksidasi. Produk bergantung pada kekuatan dan selektivitas sistem oksidasi."},
"2-propanol (alkohol sekunder)":{"subtype":"Oksidasi alkohol sekunder","reagents":{"Oksidator (kategori umum)":"(CH₃)₂CHOH + [O] → (CH₃)₂CO + H₂O"},
"product":"Propanon (aseton)","mechanism":"Alkohol sekunder dioksidasi menjadi keton. Perubahan ditunjukkan oleh terbentuknya gugus karbonil C=O."},
"etanal (aldehida)":{"subtype":"Reduksi aldehida","reagents":{"Agen pereduksi (kategori umum)":"CH₃CHO + 2[H] → CH₃CH₂OH"},
"product":"Etanol (alkohol primer)","mechanism":"Karbon karbonil mengalami penurunan tingkat oksidasi. Penambahan ekuivalen hidrogen mengubah gugus aldehida menjadi alkohol primer."},
"propanon (keton)":{"subtype":"Reduksi keton","reagents":{"Agen pereduksi (kategori umum)":"CH₃COCH₃ + 2[H] → CH₃CHOHCH₃"},
"product":"2-propanol (alkohol sekunder)","mechanism":"Gugus C=O pada keton direduksi menjadi gugus –CHOH sehingga terbentuk alkohol sekunder."}},
"Eliminasi":{
"bromoetana (alkil halida primer)":{"subtype":"Eliminasi (contoh E2)","reagents":{"Basa (model umum)":"CH₃CH₂Br → CH₂=CH₂ + HBr"},
"product":"Etena","mechanism":"Basa mengambil satu H dari karbon beta, sementara Br lepas dari karbon alfa. Elektron membentuk ikatan rangkap C=C secara serentak pada model E2."},
"2-bromopropana (alkil halida sekunder)":{"subtype":"Eliminasi (E1/E2 bergantung kondisi)","reagents":{"Basa (model umum)":"CH₃CHBrCH₃ → CH₃CH=CH₂ + HBr"},
"product":"Propena","mechanism":"Satu H dari karbon beta dan gugus Br dilepaskan sehingga terbentuk ikatan rangkap. Jalur E1 atau E2 tidak dapat dipastikan hanya dari nama substrat; kondisi reaksi juga diperlukan."},
"etanol (alkohol)":{"subtype":"Eliminasi / dehidrasi alkohol","reagents":{"Pelepasan air (model umum)":"CH₃CH₂OH → CH₂=CH₂ + H₂O"},
"product":"Etena","mechanism":"Gugus –OH dan satu H dari karbon bersebelahan dilepaskan sebagai air sehingga terbentuk ikatan rangkap C=C. Persamaan ini menggambarkan transformasi umum, bukan petunjuk prosedur."}}
}

if "history" not in st.session_state: st.session_state.history = []
st.markdown("""
<div class="hero">
<div style="color:#BDEAF0;font-size:.75rem;font-weight:800;letter-spacing:.1em">KELOMPOK 7 • KIMIA ORGANIK</div>
<h1>⚗️ ReaksiKu</h1>
<p>Organic Reaction Explorer — pelajari konsep, pilih senyawa, prediksi produk, dan pahami mekanisme reaksi.</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.title("⚗️ ReaksiKu")
    st.caption("Organic Reaction Explorer • Kelompok 7")
    page = st.radio("Navigasi", ["Beranda","Eksplorasi Reaksi","Materi Lengkap","Perbandingan","Latihan Kuis","Glosarium","Riwayat"])
    st.divider()
    st.caption("Media pembelajaran kimia organik")

if page == "Beranda":
    st.subheader("Selamat datang di ReaksiKu")
    st.write("ReaksiKu merupakan media pembelajaran untuk memahami empat kategori reaksi organik melalui materi, eksplorasi senyawa, prediksi produk, dan penjelasan mekanisme.")
    cols=st.columns(4)
    for col,(name,icon,desc) in zip(cols,[("Substitusi","🔁","Penggantian gugus"),("Adisi","➕","Penambahan pada pusat tak jenuh"),("Redoks","⚡","Perubahan tingkat oksidasi"),("Eliminasi","↗️","Pelepasan gugus membentuk ikatan rangkap")]):
        with col: st.markdown(f'<div class="panel"><div style="font-size:1.8rem">{icon}</div><h3>{name}</h3><p class="smallcap">{desc}</p></div>',unsafe_allow_html=True)
    st.markdown("### Mulai belajar")
    st.markdown("- **Eksplorasi Reaksi:** pilih kategori, senyawa, dan pereaksi untuk melihat prediksi produk beserta pembahasannya.\n- **Materi Lengkap:** pelajari pengertian, jenis mekanisme, faktor, contoh, dan penerapan.\n- **Latihan Kuis:** uji pemahaman dengan soal pilihan ganda dan pembahasan.")
    st.markdown(
        '<div class="notice-info">Hasil eksplorasi hanya mencakup contoh senyawa yang tersedia. '
        'Produk nyata dapat dipengaruhi struktur, pereaksi, pelarut, katalis, suhu, dan kondisi reaksi.</div>',
        unsafe_allow_html=True
    )

elif page == "Eksplorasi Reaksi":
    st.title("Eksplorasi dan Prediksi Produk")
    st.write("Pilih senyawa tertentu untuk melihat bagaimana senyawa tersebut bereaksi dan produk apa yang dapat terbentuk.")
    st.markdown(
        '<div class="notice-warning">Prediksi bersifat edukatif untuk contoh yang tercantum. '
        'Aplikasi tidak menebak produk dari senyawa bebas yang belum memiliki data reaksi.</div>',
        unsafe_allow_html=True
    )
    category=st.selectbox("1. Kategori reaksi",list(EXPLORER.keys()),key="explore_category")
    compound=st.selectbox("2. Pilih senyawa",list(EXPLORER[category].keys()),key="explore_compound")
    item=EXPLORER[category][compound]
    reagent=st.selectbox("3. Pilih pereaksi / model reaksi",list(item["reagents"].keys()),key="explore_reagent")
    st.markdown('<div class="panel"><b>Ringkasan senyawa</b><p class="smallcap">Kategori: '+category+' • Subtipe: '+item["subtype"]+' • Senyawa awal: '+compound+'</p></div>',unsafe_allow_html=True)
    if st.button("Tampilkan hasil reaksi",type="primary",use_container_width=True):
        equation=item["reagents"][reagent]
        st.markdown("## Hasil reaksi")
        st.markdown("### Persamaan reaksi")
        st.markdown(
            f'<div class="reaction-equation">{equation}</div>',
            unsafe_allow_html=True
        )
        st.markdown("### Produk yang terbentuk")
        st.subheader(item["product"])
        st.markdown("### Pembahasan mekanisme")
        st.write(item["mechanism"])
        st.markdown("### Mengapa termasuk reaksi "+category.lower()+"?")
        explanations={
        "Substitusi":"Karena satu gugus pada senyawa awal digantikan oleh gugus lain.",
        "Adisi":"Karena atom atau gugus ditambahkan pada ikatan rangkap atau pusat karbonil.",
        "Redoks":"Karena terjadi perubahan tingkat oksidasi pada senyawa organik.",
        "Eliminasi":"Karena atom atau gugus dilepaskan dan terbentuk ikatan rangkap."}
        st.markdown(
            f'<div class="reaction-explanation">{explanations[category]}</div>',
            unsafe_allow_html=True
        )
        st.markdown("### Ringkasan pilihan")
        st.write(f"**Senyawa awal:** {compound}  \n**Kategori:** {category}  \n**Model reaksi:** {item['subtype']}  \n**Pereaksi:** {reagent}")
        st.session_state.history.insert(0,{"Waktu":datetime.now().strftime("%Y-%m-%d %H:%M"),"Kategori":category,"Senyawa":compound,"Model":item["subtype"],"Pereaksi":reagent,"Produk":item["product"]})
        st.session_state.history=st.session_state.history[:50]

elif page == "Materi Lengkap":
    st.title("Materi Lengkap Reaksi Organik")
    category=st.selectbox("Pilih materi",list(MATERIALS.keys()),key="material_category")
    m=MATERIALS[category]
    st.markdown(f'<div class="panel"><div class="kicker">Pengertian</div><p>{m["intro"]}</p><p>{m["principle"]}</p></div>',unsafe_allow_html=True)
    t1,t2,t3,t4=st.tabs(["Jenis dan mekanisme","Faktor yang memengaruhi","Contoh reaksi","Penerapan"])
    with t1:
        for title,desc in m["types"]:
            with st.expander(title,expanded=True): st.write(desc)
        if category=="Adisi":
            st.markdown("**Aturan Markovnikov dan anti-Markovnikov**")
            st.write("Pada adisi HX ke alkena tidak simetris dalam kondisi ionik biasa, orientasi umumnya mengikuti Markovnikov. Pada kondisi radikal tertentu, adisi HBr dapat memberikan orientasi anti-Markovnikov. Hasil bergantung pada pereaksi dan kondisi.")
        if category=="Eliminasi":
            st.markdown("**Aturan Zaitsev dan Hofmann**")
            st.write("Pada banyak eliminasi, alkena yang lebih tersubstitusi cenderung lebih dominan (Zaitsev). Basa besar atau kondisi tertentu dapat meningkatkan pembentukan alkena yang kurang tersubstitusi (Hofmann).")
    with t2:
        for f in m["factors"]: st.markdown("- "+f)
    with t3:
        for title,eq,desc in m["examples"]:
            st.markdown(f'<div class="panel"><h3>{title}</h3><p><b>{eq}</b></p><p>{desc}</p></div>',unsafe_allow_html=True)
    with t4:
        for use in m["uses"]: st.markdown("- "+use)

elif page == "Perbandingan":
    st.title("Perbandingan Empat Reaksi Organik")
    st.table({"Jenis reaksi":["Substitusi","Adisi","Redoks","Eliminasi"],"Ciri utama":["Penggantian atom/gugus","Penambahan atom/gugus","Perubahan bilangan oksidasi","Pelepasan atom/gugus"],"Perubahan umum":["Satu gugus digantikan","Ikatan rangkap berkurang","Oksidasi dan reduksi terjadi bersamaan","Umumnya terbentuk ikatan rangkap"],"Contoh":["Alkil halida menjadi alkohol","Alkena menjadi produk adisi","Alkohol menjadi aldehida/keton","Haloalkana menjadi alkena"]})
    st.markdown("**Cara cepat mengingat:** substitusi = mengganti; adisi = menambahkan; redoks = perubahan tingkat oksidasi; eliminasi = melepaskan.")

elif page == "Latihan Kuis":
    st.title("Latihan Kuis")
    qs=[
    ("Reaksi yang mengganti satu gugus dengan gugus lain disebut …",["Adisi","Substitusi","Eliminasi","Reduksi"],1,"Substitusi merupakan penggantian atom atau gugus dalam molekul."),
    ("Reaksi adisi paling umum terjadi pada …",["Alkena dan alkuna","Alkana saja","Alkohol jenuh saja","Asam karboksilat saja"],0,"Ikatan rangkap pada alkena dan alkuna dapat mengalami penambahan pereaksi."),
    ("Zat yang menerima elektron dan mengalami reduksi disebut …",["Reduktor","Oksidator","Katalis","Substrat"],1,"Oksidator mengoksidasi zat lain dan dirinya mengalami reduksi."),
    ("Reaksi eliminasi umumnya menghasilkan …",["Ikatan rangkap","Ikatan tunggal saja","Garam saja","Alkana jenuh"],0,"Eliminasi sering melepaskan gugus dari karbon berdekatan dan membentuk ikatan rangkap."),
    ("Mekanisme SN2 berlangsung melalui …",["Dua tahap dengan karbokation","Satu tahap serentak","Pembentukan radikal saja","Pelepasan air"],1,"SN2 berlangsung satu tahap dengan serangan nukleofil dan keluarnya gugus pergi secara bersamaan.")]
    with st.form("quiz"):
        answers=[]
        for i,(q,opts,correct,explain) in enumerate(qs):
            st.markdown(f"**{i+1}. {q}**")
            answers.append(st.radio("Pilih jawaban",opts,key=f"quiz_{i}",index=None))
        submitted=st.form_submit_button("Periksa jawaban")
    if submitted:
        score=0
        st.markdown("### Hasil dan pembahasan")
        for i,((q,opts,correct,explain),ans) in enumerate(zip(qs,answers),1):
            if ans is None:
                st.markdown(
                    f'<div class="quiz-feedback quiz-pending"><strong>Soal {i}: Belum dijawab.</strong> Silakan pelajari kembali materi, lalu coba jawab soal ini.</div>',
                    unsafe_allow_html=True
                )
            elif opts.index(ans)==correct:
                score+=1
                st.markdown(
                    f'<div class="quiz-feedback quiz-correct"><strong>Soal {i}: Jawaban benar.</strong><br>{explain}</div>',
                    unsafe_allow_html=True
                )
            else:
                st.markdown(
                    f'<div class="quiz-feedback quiz-wrong"><strong>Soal {i}: Jawaban belum tepat.</strong><br>Jawaban yang benar: <strong>{opts[correct]}</strong>.<br>{explain}</div>',
                    unsafe_allow_html=True
                )
        st.markdown(
            f'<div class="quiz-score">Nilai kuis: {score} dari {len(qs)} soal benar ({score/len(qs)*100:.0f}%).</div>',
            unsafe_allow_html=True
        )

elif page == "Glosarium":
    st.title("Glosarium")
    terms={"Alkena":"Hidrokarbon yang memiliki sedikitnya satu ikatan rangkap dua C=C.","Alkuna":"Hidrokarbon yang memiliki sedikitnya satu ikatan rangkap tiga C≡C.","Karbokation":"Spesies yang memiliki atom karbon bermuatan positif.","Nukleofil":"Spesies kaya elektron yang menyumbangkan pasangan elektron untuk membentuk ikatan.","Elektrofil":"Spesies yang menerima pasangan elektron dalam pembentukan ikatan.","Gugus pergi":"Atom atau gugus yang lepas dari molekul dengan membawa pasangan elektron ikatan.","Oksidator":"Zat yang mengoksidasi zat lain dan dirinya mengalami reduksi.","Reduktor":"Zat yang mereduksi zat lain dan dirinya mengalami oksidasi.","Substrat":"Molekul yang menjadi bahan awal atau sasaran reaksi.","Katalis":"Zat yang mengubah laju reaksi tanpa habis secara keseluruhan."}
    for term,meaning in terms.items():
        with st.expander(term): st.write(meaning)

else:
    st.title("Riwayat Eksplorasi")
    if st.session_state.history:
        df=pd.DataFrame(st.session_state.history)
        st.dataframe(df,use_container_width=True,hide_index=True)
        st.download_button("Unduh riwayat CSV",df.to_csv(index=False).encode("utf-8"),"riwayat_reaksiku.csv","text/csv")
        if st.button("Hapus riwayat"):
            st.session_state.history=[]; st.rerun()
    else: st.info("Belum ada eksplorasi pada sesi ini.")

st.divider()
st.caption("ReaksiKu • Kelompok 7 • Prediksi produk merupakan materi edukatif untuk contoh yang tersedia dan perlu disesuaikan dengan kondisi reaksi yang sebenarnya.")
