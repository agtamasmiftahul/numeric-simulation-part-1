import streamlit as st

# Konfigurasi Halaman
st.set_page_config(page_title="Simulasi Tes Numerik", page_icon="🧮", layout="centered")

st.title("🧮 Simulasi Tes Kemampuan Hitungan (Numerik)")
st.write("Terdiri dari 100 soal pilihan ganda yang mencakup Aritmatika Dasar, Deret Angka, dan Soal Cerita. Hitung dengan teliti dan tekan tombol **Kumpulkan Jawaban** di akhir halaman.")

# Data 100 Soal Numerik (Format: Pertanyaan|OpsiA|OpsiB|OpsiC|OpsiD|OpsiE|IndexJawabanBenar)
raw_data = """1. Hasil dari 25 + 15 x 4 - 20 adalah...|60|65|85|140|160|1
2. Berapakah hasil dari (120 : 4) + (15 x 3)?|65|75|85|90|105|1
3. 45% dari 200 adalah...|80|90|100|110|120|1
4. Bentuk desimal dari 3/8 adalah...|0,125|0,250|0,375|0,500|0,625|2
5. Hasil dari 1,5 + 2,75 - 0,25 adalah...|3,5|3,75|4,0|4,25|4,5|2
6. 1/4 + 1/2 = ...|3/4|1/3|2/6|1/8|3/8|0
7. Berapakah 12,5% dari 800?|80|90|100|125|150|2
8. Jika 3x - 5 = 16, maka nilai x adalah...|5|6|7|8|9|2
9. Hasil kali dari 0,5 x 0,8 adalah...|0,4|4,0|0,04|40|0,44|0
10. (8 + 4)^2 - 100 = ...|24|34|44|54|64|2
11. 2/5 dari 250 adalah...|50|75|100|125|150|2
12. Nilai dari akar kuadrat 144 ditambah akar kuadrat 25 adalah...|15|16|17|18|19|2
13. 33,33% dari 150 adalah...|30|40|50|60|75|2
14. Hasil dari -15 + (-12) - (-10) adalah...|-27|-17|-7|7|17|1
15. 5^3 - 2^4 = ...|109|119|121|125|133|0
16. (0,6 x 0,5) + 0,2 = ...|0,3|0,4|0,5|0,6|0,8|2
17. 3/4 dibagi 1/2 sama dengan...|1,25|1,5|1,75|2,0|2,5|1
18. Berapakah 20% dari 15% dari 1000?|15|20|25|30|35|3
19. Jika y = 4, berapakah nilai dari 2y^2 - 3y?|15|18|20|24|32|2
20. 75/100 disederhanakan menjadi...|1/4|1/2|3/4|4/5|5/6|2
21. Akar pangkat tiga dari 512 adalah...|6|7|8|9|10|2
22. 12 + 12 : 12 + 12 = ...|13|14|24|25|26|3
23. Berapa hasil dari 1/3 + 1/6?|1/9|2/9|1/2|2/3|5/6|2
24. 0,125 setara dengan pecahan...|1/5|1/6|1/7|1/8|1/9|3
25. 40 x 0,25 - 5 = ...|2|5|8|10|15|1
26. 15% dari X adalah 45. Maka nilai X adalah...|200|250|300|350|400|2
27. Hasil perhitungan 0,9 : 0,3 = ...|0,3|3|30|0,03|9|1
28. 2,5 abad + 1,5 windu = ... tahun.|250|262|252|260|270|1
29. Jika a=2 dan b=3, maka (a+b)^2 - a^2 - b^2 = ...|6|10|12|14|18|2
30. Nilai dari (1/2)^3 adalah...|1/6|1/8|1/4|3/2|1/2|1
31. 7,5% setara dengan...|75/100|7,5/10|3/40|3/4|7/50|2
32. (20 x 5) - (50 : 2) = ...|75|80|85|90|100|0
33. Angka kelipatan persekutuan terkecil (KPK) dari 12 dan 18 adalah...|24|36|48|54|72|1
34. Deret angka: 2, 4, 6, 8, 10, ... Angka selanjutnya adalah...|11|12|13|14|15|1
35. Deret angka: 1, 3, 5, 7, 9, ... Angka selanjutnya adalah...|10|11|12|13|15|1
36. Deret angka: 1, 4, 9, 16, 25, ... Angka selanjutnya adalah...|30|32|36|40|49|2
37. Deret angka: 2, 4, 8, 16, 32, ... Angka selanjutnya adalah...|48|54|60|64|128|3
38. Deret angka: 100, 95, 85, 70, 50, ... Angka selanjutnya adalah...|20|25|30|35|40|1
39. Deret angka: 3, 6, 12, 24, 48, ... Angka selanjutnya adalah...|72|84|96|108|120|2
40. Deret angka: 1, 1, 2, 3, 5, 8, 13, ... Angka selanjutnya adalah...|18|21|24|26|34|1
41. Deret angka: 5, 10, 15, 20, 25, ... Angka selanjutnya adalah...|30|35|40|45|50|0
42. Deret angka: 50, 48, 44, 38, 30, ... Angka selanjutnya adalah...|18|20|22|24|26|1
43. Deret angka: 2, 5, 10, 17, 26, ... Angka selanjutnya adalah...|35|36|37|38|39|2
44. Deret angka: 128, 64, 32, 16, 8, ... Angka selanjutnya adalah...|2|4|6|0|-8|1
45. Deret angka: 1, 8, 27, 64, ... Angka selanjutnya adalah...|100|121|125|144|216|2
46. Deret angka: 4, 7, 12, 19, 28, ... Angka selanjutnya adalah...|37|38|39|40|41|2
47. Deret angka: 3, 4, 7, 11, 18, 29, ... Angka selanjutnya adalah...|40|43|47|51|55|2
48. Deret angka: 10, 12, 16, 22, 30, ... Angka selanjutnya adalah...|38|40|42|44|46|1
49. Deret angka: 1/2, 1, 2, 4, 8, ... Angka selanjutnya adalah...|10|12|14|16|32|3
50. Deret angka: 100, 90, 81, 73, ... Angka selanjutnya adalah...|64|65|66|67|68|2
51. Deret angka: 2, 3, 5, 8, 12, ... Angka selanjutnya adalah...|15|16|17|18|19|2
52. Deret angka: Z, X, V, T, ... Huruf selanjutnya adalah...|S|R|Q|P|O|1
53. Deret huruf: A, C, F, J, ... Huruf selanjutnya adalah...|M|N|O|P|Q|2
54. Deret angka: 11, 22, 33, 44, ... Angka selanjutnya adalah...|50|55|60|65|66|1
55. Deret angka: 5, 6, 8, 11, 15, ... Angka selanjutnya adalah...|18|19|20|21|22|2
56. Deret angka: 99, 92, 85, 78, ... Angka selanjutnya adalah...|69|70|71|72|73|2
57. Deret angka: 1, 2, 6, 24, 120, ... Angka selanjutnya adalah...|480|600|720|840|960|2
58. Deret angka: -3, 0, 3, 6, 9, ... Angka selanjutnya adalah...|11|12|13|14|15|1
59. Deret angka: 20, 19, 17, 14, 10, ... Angka selanjutnya adalah...|4|5|6|7|8|1
60. Deret angka: 1, 2, 4, 7, 11, 16, ... Angka selanjutnya adalah...|20|21|22|23|24|2
61. Deret angka: 10, 20, 15, 30, 25, 50, ... Angka selanjutnya adalah...|40|45|55|60|100|1
62. Deret angka: 3, 9, 27, 81, ... Angka selanjutnya adalah...|162|243|324|405|486|1
63. Deret angka: 1, 3, 4, 7, 11, 18, ... Angka selanjutnya adalah...|27|28|29|30|31|2
64. Deret angka: 5, 8, 13, 21, 34, ... Angka selanjutnya adalah...|47|50|55|60|68|2
65. Deret huruf: B, D, G, K, ... Huruf selanjutnya adalah...|O|P|Q|R|S|1
66. Deret angka: 2, 6, 12, 20, 30, ... Angka selanjutnya adalah...|40|42|44|46|48|1
67. Sebuah tim analis mengintegrasikan data dari 54 instansi. Jika 1 instansi butuh 2 jam kerja, dan tim bekerja 9 jam per hari, berapa hari yang dibutuhkan?|10|11|12|13|14|2
68. Jarak dari kantor ke lokasi proyek adalah 120 km. Jika kecepatan rata-rata mobil 60 km/jam, berapa jam waktu tempuhnya?|1,5|2|2,5|3|3,5|1
69. Harga sebuah tas setelah diskon 20% adalah Rp 80.000. Berapakah harga awalnya?|90.000|96.000|100.000|120.000|150.000|2
70. Budi membeli 3 lusin buku. Jika harga 1 buku Rp 5.000, berapa total yang harus dibayar?|15.000|150.000|180.000|200.000|220.000|2
71. Seorang data scientist dapat membuat 1 model prediksi dalam 4 hari. Berapa model yang bisa dibuat dalam 28 hari?|5|6|7|8|9|2
72. Jika 5 pekerja dapat menyelesaikan tugas dalam 12 hari, berapa hari jika dikerjakan oleh 10 pekerja?|4|5|6|7|8|2
73. Pak Joko meminjam uang di Koperasi sebesar Rp 2.000.000 dengan bunga 1% per bulan. Berapa bunga yang dibayar dalam 6 bulan?|10.000|20.000|60.000|120.000|200.000|3
74. Perbandingan kelereng Andi dan Budi adalah 3 : 5. Jika jumlah kelereng mereka 40, berapa kelereng Budi?|15|20|25|30|35|2
75. Sebuah mobil membutuhkan 5 liter bensin untuk menempuh 60 km. Berapa liter untuk menempuh 180 km?|10|12|15|18|20|2
76. Ani berusia 8 tahun lebih tua dari adiknya. Jika jumlah umur mereka 24 tahun, berapa umur Ani?|12|14|16|18|20|2
77. Koperasi menjual beras seharga Rp 12.000/kg. Jika untung yang diambil 20% dari harga beli, berapakah harga belinya?|9.000|9.600|10.000|11.000|14.400|2
78. Seorang pengembang menyelesaikan pembuatan dashboard 40% dalam waktu 2 hari. Berapa hari lagi yang dibutuhkan untuk menyelesaikannya (asumsi kecepatan tetap)?|2|3|4|5|6|1
79. Jarak Sumenep ke Surabaya ditempuh kereta dalam 4 jam dengan kecepatan 60 km/jam. Jika ingin tiba dalam 3 jam, berapa kecepatannya?|70|75|80|85|90|2
80. Pipa A mengisi tangki dalam 2 jam, Pipa B dalam 3 jam. Jika dibuka bersama, tangki penuh dalam...|1 jam|1,2 jam|1,5 jam|2,5 jam|5 jam|1
81. Gaji seorang karyawan naik 10% menjadi Rp 5.500.000. Gaji sebelum naik adalah...|4.500.000|4.800.000|5.000.000|5.200.000|6.000.000|2
82. Sebuah proyek web app ditargetkan selesai dalam 30 hari oleh 15 orang. Setelah 10 hari, 5 orang sakit. Berapa lama tambahan waktu penyelesaiannya?|5 hari|10 hari|15 hari|20 hari|30 hari|1
83. Sebuah kubus memiliki volume 343 cm3. Luas salah satu sisinya adalah...|36|49|64|81|100|1
84. Sisa Hasil Usaha (SHU) Koperasi dibagikan proporsional. Jika total SHU Rp 10 Juta dan partisipasi modal Rina 5%, berapa SHU yang diterimanya?|50.000|100.000|250.000|500.000|1.000.000|3
85. Sepatu dibeli seharga Rp 200.000 lalu dijual rugi 15%. Berapa harga jualnya?|150.000|170.000|185.000|215.000|230.000|1
86. Nilai ujian 5 siswa: 70, 80, 85, 90, x. Jika rata-ratanya 82, berapakah x?|80|82|85|88|90|2
87. Waktu luang Rian digunakan 1/3 untuk membaca dan 1/4 untuk olahraga. Sisa waktunya 10 jam. Total waktu luangnya adalah...|12|18|20|24|30|3
88. Ibu membeli 2,5 kg telur seharga Rp 28.000/kg dan 3 kg gula seharga Rp 15.000/kg. Total belanjaannya adalah...|100.000|105.000|110.000|115.000|120.000|3
89. Seorang turis asing menukar USD 500 saat kurs Rp 15.000. Berapa rupiah yang diterima?|6.500.000|7.000.000|7.500.000|8.000.000|8.500.000|2
90. Sebidang tanah berbentuk persegi panjang memiliki keliling 60m. Jika panjangnya 20m, berapakah luasnya?|100|200|300|400|600|1
91. Dari 40 pelamar Bappeda, 25 mahir Python, 20 mahir SQL, dan 10 mahir keduanya. Berapa orang yang tidak mahir keduanya?|5|10|15|20|25|0
92. Tabungan Tina di Bank Rp 5.000.000 dengan bunga majemuk 10% per tahun. Berapa tabungannya setelah 2 tahun?|5.500.000|6.000.000|6.050.000|6.100.000|6.500.000|2
93. Kereta berangkat pukul 08:15 dan tiba pukul 11:45. Lama perjalanan adalah...|3 jam|3 jam 15 menit|3 jam 30 menit|4 jam|4 jam 15 menit|2
94. Selisih uang Amir dan Budi Rp 10.000. Perbandingannya 3 : 5. Jumlah uang mereka adalah...|20.000|30.000|40.000|50.000|60.000|2
95. Sebuah mesin fotokopi mencetak 100 lembar dalam 5 menit. Berapa lama untuk mencetak 400 lembar?|10|15|20|25|30|2
96. Sebuah drum berisi minyak 3/4 penuh. Jika ditambah 15 liter, drum tersebut penuh. Kapasitas drum adalah...|40|45|50|60|75|3
97. Dalam kotak ada 3 bola merah, 4 biru, 5 hijau. Peluang terambilnya bola biru adalah...|1/2|1/3|1/4|3/12|5/12|1
98. Pak Tono memanen padi 1,2 ton. 20%-nya disimpan, sisanya dijual. Berapa kg padi yang dijual?|800|960|1000|1060|1100|1
99. Bantal tidur merek tertentu didiskon dari harga Rp 150.000 menjadi Rp 105.000. Persentase diskonnya adalah...|15%|20%|25%|30%|35%|3
100. Jika x = berat 5 karung beras @ 25kg, dan y = berat 6 peti telur @ 20kg. Maka...|x > y|x < y|x = y|x = 2y|y = 2x|0"""

# Parsing logika soal
questions = []
for line in raw_data.strip().split("\n"):
    parts = line.split("|")
    if len(parts) == 7:
        questions.append({
            "q": parts[0],
            "opts": parts[1:6],
            "ans_idx": int(parts[6])
        })

# Membuat Form Kuis
with st.form("quiz_numerik"):
    user_answers = []
    
    for i, item in enumerate(questions):
        # Pembagian Kategori Soal
        if i == 0:
            st.subheader("Bagian 1: Aritmatika Dasar (Soal 1-33)")
            st.caption("Menguji kemampuan hitung dasar seperti penjumlahan, persentase, dan pecahan.")
        elif i == 33:
            st.markdown("---")
            st.subheader("Bagian 2: Deret Angka (Soal 34-66)")
            st.caption("Menguji logika dalam menemukan pola pada barisan angka maupun huruf.")
        elif i == 66:
            st.markdown("---")
            st.subheader("Bagian 3: Soal Cerita (Soal 67-100)")
            st.caption("Mengaplikasikan matematika dalam kasus kehidupan sehari-hari dan profesional.")
            
        options_with_labels = [f"{chr(65+j)}. {opt}" for j, opt in enumerate(item["opts"])]
        
        ans = st.radio(item["q"], options_with_labels, index=None, key=f"num_q_{i}")
        user_answers.append(ans)
        st.write("") 

    st.markdown("---")
    submitted = st.form_submit_button("Kumpulkan Jawaban & Cek Skor")

# Logika Penilaian
if submitted:
    score = 0
    salah = []
    
    for i, item in enumerate(questions):
        correct_option_label = f"{chr(65+item['ans_idx'])}. {item['opts'][item['ans_idx']]}"
        
        if user_answers[i] == correct_option_label:
            score += 1
        else:
            salah.append({
                "no": i + 1,
                "kategori": "Aritmatika Dasar" if i < 33 else ("Deret Angka" if i < 66 else "Soal Cerita"),
                "jawaban_user": user_answers[i] if user_answers[i] else "Tidak diisi",
                "jawaban_benar": correct_option_label
            })
            
    st.success(f"🧮 Skor Tes Numerik Kamu: {score} / 100")
    
    if score < 100:
        with st.expander("Lihat Soal yang Dijawab Salah & Kunci Jawabannya"):
            for err in salah:
                st.write(f"**Soal {err['no']}** ({err['kategori']})")
                st.write(f"❌ Jawabanmu: {err['jawaban_user']}")
                st.write(f"✅ Seharusnya: {err['jawaban_benar']}")
                st.write("---")
