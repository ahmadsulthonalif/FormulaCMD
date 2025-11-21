# ===========================================================
# Formula
# ===========================================================
import os
import platform
import time
import sys


# ===========================================================
# WARNA
# ===========================================================
HITAM = "\033[30m"
GOLD = "\033[33m"   # Kuning
WHITE = "\033[97m"  
CYAN = "\033[96m"
RESET = "\033[0m"
BOLD = "\033[1m"
BG_GOLD = "\033[43m"
RED = "\033[31m"
GREEN = "\033[32m"
BIRU = "\033[34m"
BG_MERAH = "\033[41m"


# ===========================================================
# UTILITIES - ANIMATIONS + CLEAR + VARIABEL
# ===========================================================
def clear_screen():
    """Bersihkan layar terminal dengan fallback."""
    try:
        os.system("cls" if os.name == "nt" else "clear")
    except Exception:
        print("\n" * 120)

def animasi_baris(teks, delay=0.02):
    """Tampilkan tiap baris dengan jeda (berguna untuk header panjang)."""
    for line in teks.splitlines():
        print(line)
        time.sleep(delay)

def typing(text, speed=0.005):
    """Animasi mengetik per karakter (lebih cepat, karena materi panjang)."""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed)
    print()

def loading_bar(iterations=20):
    for i in range(iterations + 1):
        bar = "█" * i + "-" * (iterations - i)
        sys.stdout.write(f"\r[{bar}] {int(i/iterations*100)}%")
        sys.stdout.flush()
        time.sleep(0.1)
    print()


score_fisika = 0


score_kimia = 0


# ===========================================================
# OPENING MESSAGE
# ===========================================================
opening_msg =f'''

{CYAN}{BOLD}<=---=---=---=---=---=---=---=---=---=---=---=---=---=>{RESET}
{CYAN}{BOLD}           <=-=-=-=-= Formula =-=-=-=-=>             {RESET}
{CYAN}{BOLD}<=---=---=---=---=---=---=---=---=---=---=---=---=---=>{RESET}

        {BOLD}<======================================>
        |   Di era yang serba digital,         |
        |   belajar juga harus fleksibel.      |
        |   Program ini hadir buat bantu kamu  |
        |   memahami Fisika dan Kimia dengan   |
        |   cara yang lebih simpel dan modern. |
        <======================================>{RESET}

'''


# ===========================================================
# MESSAGES ERROR
# ===========================================================
invalid_msg = f"\n{BG_MERAH}{BOLD}[ WARNING ]{RESET} {GOLD}Pilihan tidak valid!{RESET}\n"
invalid_error_msg = f"\n{BG_MERAH}{BOLD}[ WARNING ]{RESET} {GOLD}Harus berupa angka!{RESET}\n"


# ===========================================================
# DATA MATERI
# ===========================================================
# ---------------- FISIKA ----------------
materi_fisika = {
    "mekanika":f'''

        <=----------------------------=>
             <~[Fisika: Mekanika]~>
        <=----------------------------=>

       \┌─────────────────────────────┐/
        │   Sub-Bab Fisika (Mekanika) │
        └─────────────────────────────┘

          ⟦ Tentukan Pilihan Anda ⟧

             {GOLD}>> 1. Kinematika <<{RESET}

{BG_MERAH}<< 2. Kembali >>{RESET}

''',

    "kinematika":f'''
        <=----------------------------=>
             <~[Fisika: Mekanika]~>
                <~[Kinematika]~>
        <=----------------------------=>

       \┌─────────────────────────────┐/
        │     Jenis - Jenis Gerak     │
        └─────────────────────────────┘
        
          ⟦ Tentukan Pilihan Anda ⟧

            {GOLD}>> 1. Gerak Lurus <<{RESET}

{BG_MERAH}<< 2. Kembali >>{RESET}

''',

    "sifat_gerak_lurus":f'''

            <=----------------------------=>
                 <~[Fisika: Mekanika]~>
                    <~[Gerak Lurus]~>
            <=----------------------------=>

           \┌─────────────────────────────┐/
            │  Sifat - Sifat Gerak Lurus  │
            └─────────────────────────────┘

           \┌───────────────────────────────┐/
            │  • Posisi berubah = bergerak  │
            │  • Posisi tetap = diam        │
            │  • Gerak bersifat relatif     │
            └───────────────────────────────┘

                ┌───────────────────────┐
                │  Besaran Gerak Lurus  │
                └───────────────────────┘

    \┌──────────────────────────────────────────────┐/
    \│ a.) Jarak dan Perpindahan (s)                │/
    \│   • Jarak = panjang lintasan (skalar)        │/
    \│   • Perpindahan = perubahan posisi (vektor)  │/
    \│                                              │/
    \│ b.) Kelajuan dan Kecepatan (v)               │/
    \│   • Kelajuan = jarak / waktu (skalar)        │/
    \│   • Kecepatan = perpindahan / waktu (vektor) │/
    \│                                              │/
    \│ c.) Percepatan (a)                           │/
    \│   • Perubahan kecepatan / waktu (vektor)     │/
    \└──────────────────────────────────────────────┘/

            ⟦ Tentukan Pilihan Anda ⟧

                 {GOLD}>> 1. GLB <<
                 >> 2. GLBB <<{RESET}

{BG_MERAH}<< 3. Kembali >>{RESET}

''',

    "glb":f'''

        <=--------------------------------------=>
                  <~[Fisika: Mekanika]~>
             <~[Gerak Lurus Beraturan (GLB)]~>
        <=--------------------------------------=>

                    `───── Rumus ─────`
                      ┌────────────┐
                      │ s = v × t  │
                      │ v = s / t  │
                      │ t = s / v  │
                      └────────────┘
            
                 ⟦ Tentukan Pilihan Anda ⟧

                 {GOLD}>> 1. Hitung Jarak (s)         <<
                 >> 2. Hitung Kecepatan (v)     <<
                 >> 3. Hitung Waktu (t)         <<{RESET}

{BG_MERAH}<< 4. Kembali >>{RESET}

''',

    "glbb":f'''

        <=-------------------------------------------=>
                    <~[Fisika: Mekanika]~>
           <~[Gerak Lurus Berubah Beraturan (GLBB)]~>
        <=-------------------------------------------=>

                     `───── Rumus ─────`
                   ┌─────────────────────┐
                   │ Vt = Vo + a t       │
                   │ S = Vo t + 1/2 a t² │
                   │ Vt² = Vo² + 2 a s   │
                   └─────────────────────┘ 

                   ⟦ Tentukan Pilihan Anda ⟧

              {GOLD}>> 1. Hitung Vt (kecepatan akhir)             <<
              >> 2. Hitung S (jarak)                        <<
              >> 3. Hitung Vt² (kecepatan akhir kuadrat)    <<{RESET}

{BG_MERAH}<< 4. Kembali >>{RESET}

'''
}


# ---------------- Kimia ----------------
materi_kimia = {
    "konsep_mol":f'''

                            <=----------------------------=>
                                <~[Kimia : Konsep Mol]~>
                            <=----------------------------=>

            ┌───────────────────────────────────────────────────────────────┐
            │ Mol adalah satuan untuk menyatakan jumlah partikel suatu zat  │
            │                                                               │
            │            =-=-= Hubungan Antar Besaran Mol =-=-=             │
            │                                                               │
            │                 Massa  →  Mol  ← Volume STP                   │ 
            └───────────────────────────────────────────────────────────────┘

                                ⟦ Tentukan Pilihan Anda ⟧

                                  {GOLD}>> 1. Alat Hitung <<{RESET}                                            

{BG_MERAH}<< 2. Kembali >>{RESET}  

''',

    "perhitungan":f'''

                <=-------------------------------=>
                      <~[Kimia : Konsep Mol]~>
                    <~[Perhitungan Konsep Mol]~>
                <=-------------------------------=>

       ⟦ Tentukan Pilihan Anda ⟧
        
<========= A. Massa dan Mol =========>
        
    {GOLD}>> 1. Massa → Mol <<
    >> 2. Mol → Massa <<{RESET}

<===== C. Volume STP dan Mol =====>

    {GOLD}>> 3. Volume STP → Mol <<
    >> 4. Mol → Volume STP <<{RESET}

{BG_MERAH}<< 5. Kembali >>{RESET}

''',

    "massa_mol":f'''

            <=-------------------------------=>
                  <~[Kimia : Konsep Mol]~>
                     <~[Massa -> Mol]~>
            <=-------------------------------=>

    /┌──────────────────────────────────────────────┐/
    /│                     RUMUS                    │/
    /├──────────────────────────────────────────────┤/
    /│  n = m / Ar      → untuk unsur               │/
    /│  n = m / Mr      → untuk senyawa             │/
    /└──────────────────────────────────────────────┘/

                ⟦ Tentukan Pilihan Anda ⟧
    
                   {GOLD}>> 1. Hitung Mol <<{RESET}

{BG_MERAH}<< 2. Kembali >>{RESET}

''',

    "mol_massa":f'''

            <=-------------------------------=>
                  <~[Kimia : Konsep Mol]~>
                     <~[Mol -> Massa]~>
            <=-------------------------------=>

    `┌──────────────────────────────────────────────┐`
    `│                     RUMUS                    │`
    `├──────────────────────────────────────────────┤`
    `│  m = n × Ar      → untuk unsur               │`
    `│  m = n × Mr      → untuk senyawa             │`
    `└──────────────────────────────────────────────┘`

                ⟦ Tentukan Pilihan Anda ⟧

                  {GOLD}>> 1. Hitung Massa <<{RESET}

{BG_MERAH}<< 2. Kembali >>{RESET}

''',

    "jumlahpartikel_mol":f'''

         <=-------------------------------=>
              <~[Kimia : Konsep Mol]~>
            <~[Jumlah Partikel -> Mol]~>
         <=-------------------------------=>

    .┌──────────────────────────────────────────────┐.
    .│                     RUMUS                    │.
    .├──────────────────────────────────────────────┤.
    .│  n = N / L                                   │.
    .│  L = 6,02 × 10^23                            │.
    .│  (L adalah Bilangan Avogadro)                │.
    .└──────────────────────────────────────────────┘.

             ⟦ Tentukan Pilihan Anda ⟧

               {GOLD}>> 1. Hitung Mol <<{RESET}

{BG_MERAH}<< 2. Kembali >>{RESET}

''',

    "volumestp_mol":f'''

            <=-------------------------------=>
                 <~[Kimia : Konsep Mol]~>
                 <~[Volume STP -> Mol]~>
            <=-------------------------------=>

    -┌──────────────────────────────────────────────┐-
    -│                     RUMUS                    │-
    -├──────────────────────────────────────────────┤-
    -│  n = V / 22,4 L                              │-
    -│  22,4 L = Volume molar gas pada keadaan STP  │-
    -└──────────────────────────────────────────────┘-

            ⟦ Tentukan Pilihan Anda ⟧
    
               {GOLD}>> 1. Hitung Mol <<{RESET}

{BG_MERAH}<< 2. Kembali >>{RESET}

''',

    "mol_volumestp":f'''

            <=-------------------------------=>
                 <~[Kimia : Konsep Mol]~>
                 <~[Mol -> Volume STP]~>
            <=-------------------------------=>

    =┌──────────────────────────────────────────────┐=
    =│                     RUMUS                    │=
    =├──────────────────────────────────────────────┤=
    =│  V = n × 22,4 L                              │=
    =│  22,4 L = volume molar gas pada keadaan STP  │=
    =└──────────────────────────────────────────────┘=

              ⟦ Tentukan Pilihan Anda ⟧

             {GOLD}>> 1. Hitung Volume STP <<{RESET}

{BG_MERAH}<< 2. Kembali >>{RESET}

'''
}


# ---------------- QUIZ ----------------
materi_quiz_fisika = {

    "soal1ui":f'''

        {GOLD}████████████
        █  SOAL 1  █
        ████████████{RESET}

''',

    "soal1":f'''

    Soal 1/5

Sebuah motor bergerak dengan kelajuan 20 m/s selama 15 detik. Berapa jarak yang ditempuh?

{CYAN}A. 200
B. 250
C. 300
D. 400{RESET}

''',

    "jawaban1":''' 

Kunci jawaban: c

        ┌─────────────────────┐
        | Informasi pada soal |
        └─────────────────────┘

Diketahui:
    1. Kelajuan (v) = 20 m/s
    2. Waktu (t)  = 15 s
Ditanya:
    jarak (s) 

        ┌──────────────┐
        | Penyelesaian |
        └──────────────┘

Penyelesaian: 
    S = v × t
    S = 20 m/s × 15 s
    S = 300 meter

''',

    "soal2ui":f'''

        {GOLD}████████████
        █  SOAL 2  █
        ████████████{RESET}

''',

    "soal2":f'''

    Soal 2/5 

Mobil melaju dengan kecepatan 72 km/jam. Berapa jarak yang ditempuh dalam 25 detik?

{CYAN}A. 350
B. 500
C. 750
D. 1800{RESET}

''',

    "jawaban2":'''

Kunci jawaban: B

        ┌─────────────────────┐
        | Informasi pada soal |
        └─────────────────────┘

Diketahui: 
    1. Kecepatan(v) = 72 km/   jam
    2. Waktu (t) = 25 detik
Ditanya:
    Jarak (s) 

        ┌─────────┐
        | Catatan |
        └─────────┘

[hati-hati karena satuan kecepatan masih dalam km/jam sedangkan dibutuhkan m/s]

        ┌──────────────┐
        | Penyelesaian |
        └──────────────┘
Maka v nya:
    72 km/jam= 20 m/s
 
    S = v × t
    S = 20 m/s × 25 s
    S = 500 meter

''',

    "soal3ui":f'''

        {GOLD}████████████
        █  SOAL 3  █
        ████████████{RESET}

''',

    "soal3":f'''

    Soal 3/5
 
Sebuah benda mula-mula diam lalu dipercepat 4 m/s² selama 5 detik. Berapa kecepatan akhirnya?

{CYAN}A. 15
B. 20
C. 25
D. 30{RESET}

''',

    "jawaban3":'''

Kunci jawaban: B

        ┌─────────────────────┐
        | Informasi pada soal |
        └─────────────────────┘

Benda mula-mula diam maka kecepatan awal : 0 (Vo=0) 
Diketahui: 
    1. Kecepatan awal (Vo) = 0 m/s
    2. Waktu (t) = 5 detik
    3. Percepatan (a) = 4 m/s²
Ditanya:
    Kecepatan akhir (Vt) 

        ┌──────────────┐
        | Penyelesaian |
        └──────────────┘

Vt = Vo + a × t
Vt = 0 + 4 × 5
Vt = 0 + 20
Vt = 20 m/s

''',

    "soal4ui":f'''

        {GOLD}████████████
        █  SOAL 4  █
        ████████████{RESET}

''',

    "soal4":f'''

    Soal 4/5 

Benda diam dipercepat 3 m/s² selama 6 detik. Berapa jarak yang ditempuh?

{CYAN}A. 18
B. 32
C. 45
D. 54{RESET}

''',

    "jawaban4":'''

Kunci jawaban: D

        ┌─────────────────────┐
        | Informasi pada soal |
        └─────────────────────┘

Benda diam maka kecepatan awal : 0 (Vo=0) 
Diketahui: 
    1. Kecepatan awal (Vo) = 0 m/s
    2. Waktu (t) = 6 detik
    3. Percepatan (a) = 3 m/s²
Ditanya:
    Jarak (s) 

        ┌──────────────┐
        | Penyelesaian |
        └──────────────┘

S = Vo × t + 1/2 a × t²
S = 0 × 6 + 1/2 × 3 × 6²
S = 0 + 54
S = 54 m/s

''',

    "soal5ui":f'''

        {GOLD}████████████
        █  SOAL 5  █
        ████████████{RESET}

''',

    "soal5":f'''

    Soal 5/5

Mobil bergerak dengan kecepatan awal 20 m/s dan mengalami perlambatan 4 m/s² hingga berhenti. Berapa jarak pengeremannya?

{CYAN}A. 50
B. 60
C. 75
D. 100{RESET}

''',

    "jawaban5":'''

Kunci jawaban: A

        ┌─────────────────────┐
        | Informasi pada soal |
        └─────────────────────┘

Diketahui bahwa mobil bergerak dan mengalami perlambatan, maka operasi nya yaitu menggunakan minus (-)
Mobil diperlambat hingga berhenti. Maka, kecepatan akhirnya adalah 0 (Vt= 0)

        ┌──────────────┐
        | Penyelesaian |
        └──────────────┘

Vt² = Vo² - 2a × S
0² = 20² - 2 × (4) × S
0 = 400 - 8S
8S = 400
S = 50

'''
}


materi_quiz_kimia = {
    "soal1ui":f'''

        {GOLD}████████████
        █  SOAL 1  █
        ████████████{RESET}

''',

    "soal1":f'''

    Soal 1/5

Suatu zat memiliki massa 12 gram. Jika massa molarnya 4 g/mol, berapa jumlah mol zat tersebut?

{CYAN}A. 1 mol
B. 2 mol
C. 3 mol
D. 4 mol{RESET}

''',

    "jawaban1":'''

Kunci jawaban: C

        ┌─────────────────────┐
        | Informasi pada soal |
        └─────────────────────┘

Diketahui:
    1. Massa (m) = 12 g
    2. Mr = 4 g/mol
Ditanya: 
    Mol

        ┌─────────┐
        | Catatan |
        └─────────┘

Gunakan rumus dasar mol = massa / Mr.

        ┌──────────────┐
        | Penyelesaian |
        └──────────────┘

n = m / Mr
n = 12 / 4
n = 3 mol

''',

    "soal2ui":f'''

        {GOLD}████████████
        █  SOAL 2  █
        ████████████{RESET}

''',

    "soal2":f'''

    Soal 2/5

Diketahui 0,5 mol gas berada pada kondisi STP. Berapa volumenya?

{CYAN}A. 11,2 L
B. 22,4 L
C. 33,6 L
D. 5,6 L{RESET}

''',

    "jawaban2":'''

Kunci jawaban: A

        ┌─────────────────────┐
        | Informasi pada soal |
        └─────────────────────┘

Diketahui:
    1. n = 0,5 mol
    2. Kondisi STP
Ditanya: 
    Volume (V)

        ┌─────────┐
        | Catatan |
        └─────────┘

Volume molar gas di STP = 22,4 L/mol.

        ┌──────────────┐
        | Penyelesaian |
        └──────────────┘

V = n × 22,4
V = 0,5 × 22,4
V = 11,2 L

''',

    "soal3ui":f'''

        {GOLD}████████████
        █  SOAL 3  █
        ████████████{RESET}

''',

    "soal3":f'''

    Soal 3/5

Gas nitrogen memiliki volume 44,8 L pada STP. Berapa jumlah mol gas tersebut?

{CYAN}A. 1 mol
B. 1,5 mol
C. 2 mol
D. 0,5 mol{RESET}

''',

    "jawaban3":'''

Kunci jawaban: C

        ┌─────────────────────┐
        | Informasi pada soal |
        └─────────────────────┘

Diketahui:
    1. Volume = 44,8 L
    2. Kondisi STP
Ditanya: 
    Mol (n)

        ┌─────────┐
        | Catatan |
        └─────────┘

1 mol gas pada STP = 22,4 L.

        ┌──────────────┐
        | Penyelesaian |
        └──────────────┘

n = V / 22,4
n = 44,8 / 22,4
n = 2 mol

''',

    "soal4ui":f'''

        {GOLD}████████████
        █  SOAL 4  █
        ████████████{RESET}

''',

    "soal4":f'''

    Soal 4/5

Berapa massa 0,25 mol zat dengan Mr = 56 g/mol?

{CYAN}A. 7 g
B. 14 g
C. 21 g
D. 28 g{RESET}

''',

    "jawaban4":'''

Kunci jawaban: B

        ┌─────────────────────┐
        | Informasi pada soal |
        └─────────────────────┘

Diketahui:
1. n = 0,25 mol
2. Mr = 56 g/mol
- Ditanya: Massa (m)

        ┌─────────┐
        | Catatan |
        └─────────┘

Gunakan rumus massa = mol × Mr.

        ┌──────────────┐
        | Penyelesaian |
        └──────────────┘

m = n × Mr
m = 0,25 × 56
m = 14 g

''',

    "soal5ui":f'''

        {GOLD}████████████
        █  SOAL 5  █
        ████████████{RESET}

''',

    "soal5":f'''

    Soal 5/5

Gas tertentu memiliki volume 22,4 L pada STP. Jika massa molarnya 32 g/mol, berapa massanya?

{CYAN}A. 16 g
B. 32 g
C. 64 g
D. 8 g{RESET}

''',

    "jawaban5":'''

Kunci jawaban: B

        ┌─────────────────────┐
        | Informasi pada soal |
        └─────────────────────┘

Diketahui:
    1. Volume = 22,4 L → jumlah mol = 1 mol
    2. Mr = 32 g/mol
Ditanya: 
    Massa (m)

        ┌─────────┐
        | Catatan |
        └─────────┘

22,4 L gas di STP = 1 mol.

        ┌──────────────┐
        | Penyelesaian |
        └──────────────┘

m = n × Mr
m = 1 × 32
m = 32 g

''' 
}


# ===========================================================
# FISIKA
# ===========================================================
def fisika():
    while True:
        clear_screen()
        animasi_baris(materi_fisika["mekanika"], 0.02)

        try:
            pilihan = int(input("Pilih [1-2]: "))
        except ValueError:
            typing(invalid_error_msg, speed=0.001)
            input("Enter...")
            continue

        if pilihan == 1:
            kinematika()
        elif pilihan == 2:
            return
        else:
            typing(invalid_msg, speed=0.001)
            input("Enter...")
            continue


# ---------------- KINEMATIKA ----------------
def kinematika():
    while True:
        clear_screen()
        animasi_baris(materi_fisika["kinematika"], 0.02)

        try:
            pilihan = int(input("Pilih [1-2]: "))
        except ValueError:
            typing(invalid_error_msg, speed=0.001)
            input("Enter...")
            continue

        if pilihan == 1:
            gerak_lurus()
        elif pilihan == 2:
            return
        else:
            typing(invalid_msg, speed=0.001)
            input("Enter...")
            continue


# ---------------- GERAK LURUS ----------------
def gerak_lurus():
    while True:
        clear_screen()
        animasi_baris(materi_fisika["sifat_gerak_lurus"], 0.02)

        try:
            pilihan = int(input("Pilih [1-3]: "))
        except ValueError:
            typing(invalid_error_msg, speed=0.001)
            input("Enter...")
            continue

        if pilihan == 1:
            sub_glb()
        elif pilihan == 2:
            sub_glbb()
        elif pilihan == 3:
            return
        else:
            typing(invalid_msg, speed=0.001)
            input("Enter...")
            continue


# ---------------- GLB ----------------
def sub_glb():
    while True:
        clear_screen()
        animasi_baris(materi_fisika["glb"], 0.02)

        try:
            pilihan = int(input("Pilih [1-4]: "))
        except ValueError:
            typing(invalid_error_msg, speed=0.001)
            input("Enter...")
            continue

        if pilihan == 1:
            try:
                v = float(input("\nv (m/s) : "))
                t = float(input("t (s) : "))
                print(f"\n{GREEN}{BOLD}s =", v * t, f"m{RESET}\n")
                input("Enter...")
            except ValueError:
                typing(invalid_error_msg, speed=0.001)
                input("Enter...")
                continue

        elif pilihan == 2:
            try:
                s = float(input("\ns (m) : "))
                t = float(input("t (s) : "))
                print(f"\n{GREEN}{BOLD}v =", s / t, f"m/s{RESET}\n")
                input("Enter...")
            except ValueError:
                print(f"\n{GREEN}{BOLD}s =", v * t, f"m{RESET}\n")
                input("Enter...")

        elif pilihan == 3:
            try:
                s = float(input("\ns (m) : "))
                v = float(input("v (m/s) : "))
                print(f"\n{GREEN}{BOLD}t =", s / v, f"s{RESET}\n")
                input("Enter...")
            except ValueError:
                print(f"\n{GREEN}{BOLD}s =", v * t, f"m{RESET}\n")
                input("Enter...")

        elif pilihan == 4:
            return

        else:
            typing(invalid_msg, speed=0.001)
            input("Enter...")
            continue


# ---------------- GLBB ----------------
def sub_glbb():
    while True:
        clear_screen()
        animasi_baris(materi_fisika["glbb"], 0.02)

        try:
            pilihan = int(input("Pilih [1-4]: "))
        except ValueError:
            typing(invalid_error_msg, speed=0.001)
            input("Enter...")
            continue

        if pilihan == 1:
            try:
                Vo = float(input("\nVo : "))
                a  = float(input("a : "))
                t  = float(input("t : "))
                print(f"\n{GREEN}{BOLD}Vt =", Vo + a*t, f"m/s{RESET}\n")
                input("Enter...")
                continue
            except ValueError:
                typing(invalid_error_msg, speed=0.001)
                input("Enter...")
                continue

        elif pilihan == 2:
            try:
                Vo = float(input("\nVo : "))
                a  = float(input("a : "))
                t  = float(input("t : "))
                print(f"\n{GREEN}{BOLD}S =", Vo*t + 0.5*a*(t**2), f"m{RESET}\n")
                input("Enter...")
                continue
            except ValueError:
                typing(invalid_error_msg, speed=0.001)
                input("Enter...")
                continue

        elif pilihan == 3:
            try:
                Vo = float(input("\nVo : "))
                a  = float(input("a : "))
                s  = float(input("s : "))
                print(f"\n{GREEN}{BOLD}Vt =", (Vo**2 + ((2*a)*s))**0.5, f"m/s{RESET}\n")
                input("Enter...")
                continue
            except ValueError:
                typing(invalid_error_msg, speed=0.001)
                input("Enter...")
                continue

        elif pilihan == 4:
            return

        else:
            typing(invalid_msg, speed=0.001)
            input("Enter...")
            continue


# ===========================================================
# KIMIA
# ===========================================================
def kimia():
    while True:
        clear_screen()
        animasi_baris(materi_kimia["konsep_mol"], 0.02)

        try:
            pilihan = int(input("Pilih [1-2]: "))
        except ValueError:
            typing(invalid_error_msg, speed=0.001)
            input("Enter...")
            continue

        if pilihan == 1:
            kimia_perhitungan()
        elif pilihan == 2:
            return
        else:
            typing(invalid_msg, speed=0.001)
            input("Enter...")
            continue


def kimia_perhitungan():
    while True:
        clear_screen()
        animasi_baris(materi_kimia["perhitungan"], 0.02)

        try:
            pilihan = int(input("Pilih [1-5]: "))
        except ValueError:
            typing(invalid_error_msg, speed=0.001)
            input("Enter...")
            continue

        if pilihan == 1:
            massa_mol()
        elif pilihan == 2:
            mol_massa()
        elif pilihan == 3:
            volume_stp()
        elif pilihan == 4:
            mol_volume_stp()
        elif pilihan == 5:
            return
        else:
            typing(invalid_msg, speed=0.001)
            input("Enter...")
            continue


# ---------------- Massa -> Mol ----------------
def massa_mol():
    while True:
        clear_screen()
        animasi_baris(materi_kimia["massa_mol"], 0.02)

        try:
            pilihan = int(input("Pilih [1-2]: "))
        except ValueError:
            typing(invalid_error_msg, speed=0.001)
            input("Enter...")
            continue
      
        if pilihan == 1:
            try:
                massa = float(input("\nMassa (g) : "))
                mr    = float(input("Ar/Mr : "))
                print(f"\n{GREEN}{BOLD}Mol =", massa / mr, f"mol{RESET}\n")
                input("Enter...")
                continue
            except ValueError:
                typing(invalid_error_msg, speed=0.001)
                input("Enter...")
                continue

        elif pilihan == 2:
            return

        else:
            typing(invalid_msg, speed=0.001)
            input("Enter...")
            continue


# ---------------- Mol -> Massa ----------------
def mol_massa():
    while True:
        clear_screen()
        animasi_baris(materi_kimia["mol_massa"], 0.02)

        try:
            pilihan = int(input("Pilih [1-2]: "))
        except ValueError:
            typing(invalid_error_msg, 0.001)
            input("Enter...")
            continue

        if pilihan == 1:
            try:
                mol = float(input("\nMol: "))
                mr  = float(input("Ar/Mr: "))
                print(f"\n{GREEN}{BOLD}Massa =", mol * mr, f"g{RESET}\n")
                input("Enter...")
                continue
            except ValueError:
                typing(invalid_error_msg, 0.001)
                input("Enter...")
                continue

        elif pilihan == 2:
            return

        else:
            typing(invalid_msg, 0.001)
            input("Enter...")
            continue


# ---------------- Volume STP -> Mol ----------------
def volume_stp():
    while True:
        clear_screen()
        animasi_baris(materi_kimia["volumestp_mol"], 0.02)

        try:
            pilihan = int(input("Pilih [1-2]: "))
        except ValueError:
            typing(invalid_error_msg, 0.001)
            input("Enter...")
            continue

        if pilihan == 1:
            try:
                V = float(input("\nVolume (L): "))
                print(f"\n{GREEN}{BOLD}Mol =", V / 22.4, f"mol{RESET}\n")
                input("Enter...")
                continue
            except ValueError:
                typing(invalid_error_msg, 0.001)
                input("Enter...")
                continue

        elif pilihan == 2:
            return
        
        else:
            typing(invalid_msg, 0.001)
            input("Enter...")
            continue


# ---------------- Mol -> Volume STP ----------------
def mol_volume_stp():
    while True:
        clear_screen()
        animasi_baris(materi_kimia["mol_volumestp"], 0.02)

        try:
            pilihan = int(input("Pilih [1-2]: "))
        except ValueError:
            typing(invalid_error_msg, 0.001)
            input("Enter...")
            continue

        if pilihan == 1:
            try:
                mol = float(input("\nMol: "))
                print(f"\n{GREEN}{BOLD}Volume (STP) =", mol * 22.4, f"L{RESET}\n")
                input("Enter...")
                continue
            except ValueError:
                typing(invalid_error_msg, 0.001)
                input("Enter...")
                continue

        elif pilihan == 2:
            return
        
        else:
            typing(invalid_msg, 0.001)
            input("Enter...")
            continue


# ===========================================================
# QUIZ Placeholder
# ===========================================================
def quiz():
    while True:
        clear_screen()
        animasi_baris(f'''
                      
──────────────◆ Selamat Datang Quiz ◆───────────────
               
        Silahkan pilih mapel yang ingin quiz:
                      
                {GOLD}>> 1. Fisika <<
                >> 2. Kimia  <<{RESET}

{BG_MERAH}<< 3. Kembali >>{RESET}    
               
''', 0.02)
        
        try:
            pilihan = int(input("Tentukan pilihan anda [1-3]: "))
        except ValueError:
            typing(invalid_error_msg, 0.001)
            input("Enter...")
            continue

        if pilihan == 1:
            clear_screen()
            print("LOADING\n")
            loading_bar()
            quiz_fisika()
        elif pilihan == 2:
            clear_screen()
            print("LOADING\n")
            loading_bar()
            quiz_kimia()
        elif pilihan == 3:
            return
        else:
            typing(invalid_msg, 0.001)
            input("Enter...")
            continue
                

# ===========================================================
# Quiz Fisika
# ===========================================================
def quiz_fisika():
    while True:
        clear_screen()
        typing(materi_quiz_fisika["soal1ui"], 0.001)
        input("Enter untuk melanjutkan")
        quiz_fisika_soal1()


def quiz_fisika_soal1():
    global score_fisika

    while True:
        clear_screen()
        animasi_baris(materi_quiz_fisika["soal1"], 0.02)

        pilihan = input("silahkan pilih jawaban anda [a/b/c/d]: ").lower()

        if pilihan not in ["a", "b", "c", "d"]:
            typing(f"\n{BG_MERAH}{BOLD}[ WARNING ]{RESET} {GOLD}Harus berupa huruf!{RESET}\n", 0.001)
            input("Enter...")
            continue

        if pilihan == "a":
            clear_screen()
            typing(f"Jawaban anda {RED}salah{RESET}", speed=0.001)

        elif pilihan == "b":
            clear_screen()
            typing(f"Jawaban anda {RED}salah{RESET}", speed=0.001)

        elif pilihan == "c":
            score_fisika += 20
            clear_screen()
            typing(f"Jawaban anda {GREEN}benar{RESET}", speed=0.001)

        elif pilihan == "d":
            clear_screen()
            typing(f"Jawaban anda {RED}salah{RESET}", speed=0.001)

        else:
            typing(invalid_msg, 0.001)
            input("Enter...")
            continue

        animasi_baris(materi_quiz_fisika["jawaban1"], 0.02)
        input("\nEnter untuk melanjutkan...")
        clear_screen()
        typing(materi_quiz_fisika["soal2ui"], speed=0.001)
        input("\nEnter untuk melanjutkan...")
        quiz_fisika_soal2()


def quiz_fisika_soal2():
    global score_fisika

    while True:
        clear_screen()
        typing(materi_quiz_fisika["soal2"], speed=0.001)

        pilihan = input("silahkan pilih jawaban anda [a/b/c/d]: ").lower()

        if pilihan not in ["a", "b", "c", "d"]:
            typing(f"\n{BG_MERAH}{BOLD}[ WARNING ]{RESET} {GOLD}Harus berupa huruf!{RESET}\n", 0.001)
            input("Enter...")
            continue

        if pilihan == "a":
            clear_screen()
            typing(f"Jawaban anda {RED}salah{RESET}", speed=0.001)

        elif pilihan == "b":
            score_fisika += 20
            clear_screen()
            typing(f"Jawaban anda {GREEN}benar{RESET}", speed=0.001)

        elif pilihan == "c":
            clear_screen()
            typing(f"Jawaban anda {RED}salah{RESET}", speed=0.001)

        elif pilihan == "d":
            clear_screen()
            typing(f"Jawaban anda {RED}salah{RESET}", speed=0.001)

        else:
            typing(invalid_msg, 0.001)
            input("Enter...")
            continue

        animasi_baris(materi_quiz_fisika["jawaban2"], 0.02)
        input("\nEnter untuk melanjutkan...")
        clear_screen()
        typing(materi_quiz_fisika["soal3ui"], speed=0.001)
        input("\nEnter untuk melanjutkan...")
        quiz_fisika_soal3()


def quiz_fisika_soal3():
        global score_fisika

        while True:
            clear_screen()
            typing(materi_quiz_fisika["soal3"], speed=0.001)

            pilihan = input("silahkan pilih jawaban anda [a/b/c/d]: ").lower()

            if pilihan not in ["a", "b", "c", "d"]:
                typing(f"\n{BG_MERAH}{BOLD}[ WARNING ]{RESET} {GOLD}Harus berupa huruf!{RESET}\n", 0.001)
                input("Enter...")
                continue

            if pilihan == "a":
                clear_screen()
                typing(f"Jawaban anda {RED}salah{RESET}", speed=0.001)

            elif pilihan == "b":
                score_fisika += 20
                clear_screen()
                typing(f"Jawaban anda {GREEN}benar{RESET}", speed=0.001)

            elif pilihan == "c":
                clear_screen()
                typing(f"Jawaban anda {RED}salah{RESET}", speed=0.001)

            elif pilihan == "d":
                clear_screen()
                typing(f"Jawaban anda {RED}salah{RESET}", speed=0.001)

            else:
                typing(invalid_msg, 0.001)
                input("Enter...")
                continue

            animasi_baris(materi_quiz_fisika["jawaban3"], 0.02)
            input("\nEnter untuk melanjutkan...")
            clear_screen()
            typing(materi_quiz_fisika["soal4ui"], speed=0.001)
            input("\nEnter untuk melanjutkan...")
            quiz_fisika_soal4()


def quiz_fisika_soal4():
        global score_fisika

        while True:
            clear_screen()
            typing(materi_quiz_fisika["soal4"], speed=0.001)

            pilihan = input("silahkan pilih jawaban anda [a/b/c/d]: ").lower()

            if pilihan not in ["a", "b", "c", "d"]:
                typing(f"\n{BG_MERAH}{BOLD}[ WARNING ]{RESET} {GOLD}Harus berupa huruf!{RESET}\n", 0.001)
                input("Enter...")
                continue

            if pilihan == "a":
                clear_screen()
                typing(f"Jawaban anda {RED}salah{RESET}", speed=0.001)

            elif pilihan == "b":
                clear_screen()
                typing(f"Jawaban anda {RED}salah{RESET}", speed=0.001)

            elif pilihan == "c":
                clear_screen()
                typing(f"Jawaban anda {RED}salah{RESET}", speed=0.001)

            elif pilihan == "d":
                score_fisika += 20
                clear_screen()
                typing(f"Jawaban anda {GREEN}benar{RESET}", speed=0.001)

            else:
                typing(invalid_msg, 0.001)
                input("Enter...")
                continue

            animasi_baris(materi_quiz_fisika["jawaban4"], 0.02)
            input("\nEnter untuk melanjutkan...")
            clear_screen()
            typing(materi_quiz_fisika["soal5ui"], speed=0.001)
            input("\nEnter untuk melanjutkan...")
            quiz_fisika_soal5()


def quiz_fisika_soal5():
    global score_fisika

    while True:
        clear_screen()
        typing(materi_quiz_fisika["soal5"], speed=0.001)

        pilihan = input("silahkan pilih jawaban anda [a/b/c/d]: ").lower()

        if pilihan not in ["a", "b", "c", "d"]:
            typing(f"\n{BG_MERAH}{BOLD}[ WARNING ]{RESET} {GOLD}Harus berupa huruf!{RESET}\n", 0.001)
            input("Enter...")
            continue

        if pilihan == "a":
            score_fisika += 20
            clear_screen()
            typing(f"Jawaban anda {GREEN}benar{RESET}", speed=0.001)

        elif pilihan == "b":
            clear_screen()
            typing(f"Jawaban anda {RED}salah{RESET}", speed=0.001)

        elif pilihan == "c":
            clear_screen()
            typing(f"Jawaban anda {RED}salah{RESET}", speed=0.001)

        elif pilihan == "d":
            clear_screen()
            typing(f"Jawaban anda {RED}salah{RESET}", speed=0.001)

        else:
            typing(invalid_msg, 0.001)
            input("Enter...")
            continue

        animasi_baris(materi_quiz_fisika["jawaban5"], 0.02)
        input("\nEnter untuk melanjutkan...")
        tampilkan_score_akhir_fisika()


def tampilkan_score_akhir_fisika():
    global score_fisika
    while True:
        clear_screen()
        typing(f'''
               
        ════════════════════════════════════════
        |         HASIL AKHIR QUIZ             |
        ════════════════════════════════════════
                       
              {BG_GOLD}Persentase : {score_fisika}%{RESET}
                       
        ════════════════════════════════════════
        | Terima kasih sudah mengikuti quiz!   |
        ════════════════════════════════════════

''')
        input("Enter untuk keluar dari program...")
        clear_screen()
        typing('''
               
    ╔═══════════════════════════════════════╗
    ║  >> TERIMA KASIH TELAH BERKUNJUNG <<  ║
    ╚═══════════════════════════════════════╝
               
               ''', 0.001)
        sys.exit()



# ===========================================================
# Quiz Kimia
# ===========================================================
def quiz_kimia():
    while True:
        clear_screen()
        typing(materi_quiz_kimia["soal1ui"], 0.001)
        input("Enter untuk melanjutkan")
        quiz_kimia_soal1()


def quiz_kimia_soal1():
    global score_kimia

    while True:
        clear_screen()
        animasi_baris(materi_quiz_kimia["soal1"], 0.02)

        pilihan = input("silahkan pilih jawaban anda [a/b/c/d]: ").lower()

        if pilihan not in ["a", "b", "c", "d"]:
            typing(f"\n{BG_MERAH}{BOLD}[ WARNING ]{RESET} {GOLD}Harus berupa huruf!{RESET}\n", 0.001)
            input("Enter...")
            continue

        if pilihan == "a":
            clear_screen()
            typing(f"Jawaban anda {RED}salah{RESET}", speed=0.001)

        elif pilihan == "b":
            clear_screen()
            typing(f"Jawaban anda {RED}salah{RESET}", speed=0.001)

        elif pilihan == "c":
            score_kimia += 20
            clear_screen()
            typing(f"Jawaban anda {GREEN}benar{RESET}", speed=0.001)

        elif pilihan == "d":
            clear_screen()
            typing(f"Jawaban anda {RED}salah{RESET}", speed=0.001)

        else:
            typing(invalid_msg, 0.001)
            input("Enter...")
            continue

        animasi_baris(materi_quiz_kimia["jawaban1"], 0.02)
        input("\nEnter untuk melanjutkan...")
        clear_screen()
        typing(materi_quiz_kimia["soal2ui"], speed=0.001)
        input("\nEnter untuk melanjutkan...")
        quiz_kimia_soal2()


def quiz_kimia_soal2():
    global score_kimia

    while True:
        clear_screen()
        animasi_baris(materi_quiz_kimia["soal2"], 0.02)

        pilihan = input("silahkan pilih jawaban anda [a/b/c/d]: ").lower()

        if pilihan not in ["a", "b", "c", "d"]:
            typing(f"\n{BG_MERAH}{BOLD}[ WARNING ]{RESET} {GOLD}Harus berupa huruf!{RESET}\n", 0.001)
            input("Enter...")
            continue

        if pilihan == "a":
            score_kimia += 20
            clear_screen()
            typing(f"Jawaban anda {GREEN}benar{RESET}", speed=0.001)

        elif pilihan == "b":
            clear_screen()
            typing(f"Jawaban anda {RED}salah{RESET}", speed=0.001)

        elif pilihan == "c":
            clear_screen()
            typing(f"Jawaban anda {RED}salah{RESET}", speed=0.001)

        elif pilihan == "d":
            clear_screen()
            typing(f"Jawaban anda {RED}salah{RESET}", speed=0.001)

        else:
            typing(invalid_msg, 0.001)
            input("Enter...")
            continue

        animasi_baris(materi_quiz_kimia["jawaban2"], 0.02)
        input("\nEnter untuk melanjutkan...")
        clear_screen()
        typing(materi_quiz_kimia["soal3ui"], speed=0.001)
        input("\nEnter untuk melanjutkan...")
        quiz_kimia_soal3()


def quiz_kimia_soal3():
        global score_kimia

        while True:
            clear_screen()
            animasi_baris(materi_quiz_kimia["soal3"], 0.02)

            pilihan = input("silahkan pilih jawaban anda [a/b/c/d]: ").lower()

            if pilihan not in ["a", "b", "c", "d"]:
                typing(f"\n{BG_MERAH}{BOLD}[ WARNING ]{RESET} {GOLD}Harus berupa huruf!{RESET}\n", 0.001)
                input("Enter...")
                continue

            if pilihan == "a":
                clear_screen()
                typing(f"Jawaban anda {RED}salah{RESET}", speed=0.001)

            elif pilihan == "b":
                clear_screen()
                typing(f"Jawaban anda {RED}salah{RESET}", speed=0.001)

            elif pilihan == "c":
                score_kimia += 20
                clear_screen()
                typing(f"Jawaban anda {GREEN}benar{RESET}", speed=0.001)

            elif pilihan == "d":
                clear_screen()
                typing(f"Jawaban anda {RED}salah{RESET}", speed=0.001)

            else:
                typing(invalid_msg, 0.001)
                input("Enter...")
                continue

            animasi_baris(materi_quiz_kimia["jawaban3"], 0.02)
            input("\nEnter untuk melanjutkan...")
            clear_screen()
            typing(materi_quiz_kimia["soal4ui"], speed=0.001)
            input("\nEnter untuk melanjutkan...")
            quiz_kimia_soal4()


def quiz_kimia_soal4():
        global score_kimia

        while True:
            clear_screen()
            animasi_baris(materi_quiz_kimia["soal4"], 0.02)

            pilihan = input("silahkan pilih jawaban anda [a/b/c/d]: ").lower()

            if pilihan not in ["a", "b", "c", "d"]:
                typing(f"\n{BG_MERAH}{BOLD}[ WARNING ]{RESET} {GOLD}Harus berupa huruf!{RESET}\n", 0.001)
                input("Enter...")
                continue

            if pilihan == "a":
                clear_screen()
                typing(f"Jawaban anda {RED}salah{RESET}", speed=0.001)

            elif pilihan == "b":
                score_kimia += 20
                clear_screen()
                typing(f"Jawaban anda {GREEN}benar{RESET}", speed=0.001)

            elif pilihan == "c":
                clear_screen()
                typing(f"Jawaban anda {RED}salah{RESET}", speed=0.001)

            elif pilihan == "d":
                clear_screen()
                typing(f"Jawaban anda {RED}salah{RESET}", speed=0.001)

            else:
                typing(invalid_msg, 0.001)
                input("Enter...")
                continue

            animasi_baris(materi_quiz_kimia["jawaban4"], 0.02)
            input("\nEnter untuk melanjutkan...")
            clear_screen()
            typing(materi_quiz_kimia["soal5ui"], speed=0.001)
            input("\nEnter untuk melanjutkan...")
            quiz_kimia_soal5()


def quiz_kimia_soal5():
    global score_kimia

    while True:
        clear_screen()
        animasi_baris(materi_quiz_kimia["soal5"], 0.02)

        pilihan = input("silahkan pilih jawaban anda [a/b/c/d]: ").lower()

        if pilihan not in ["a", "b", "c", "d"]:
            typing(f"\n{BG_MERAH}{BOLD}[ WARNING ]{RESET} {GOLD}Harus berupa huruf!{RESET}\n", 0.001)
            input("Enter...")
            continue

        if pilihan == "a":
            clear_screen()
            typing(f"Jawaban anda {RED}salah{RESET}", speed=0.001)

        elif pilihan == "b":
            score_kimia += 20
            clear_screen()
            typing(f"Jawaban anda {GREEN}benar{RESET}", speed=0.001)

        elif pilihan == "c":
            clear_screen()
            typing(f"Jawaban anda {RED}salah{RESET}", speed=0.001)

        elif pilihan == "d":
            clear_screen()
            typing(f"Jawaban anda {RED}salah{RESET}", speed=0.001)

        else:
            typing(invalid_msg, 0.001)
            input("Enter...")
            continue

        animasi_baris(materi_quiz_kimia["jawaban5"], 0.002)
        input("\nEnter untuk melanjutkan...")
        tampilkan_score_akhir_kimia()


def tampilkan_score_akhir_kimia():
    global score_kimia
    while True:
        clear_screen()
        typing(f'''
               
        ════════════════════════════════════════
        |         HASIL AKHIR QUIZ             |
        ════════════════════════════════════════
                       
              {BG_GOLD}Persentase : {score_kimia}%{RESET}
                       
        ════════════════════════════════════════
        | Terima kasih sudah mengikuti quiz!   |
        ════════════════════════════════════════

''')
        input("Enter untuk keluar dari program...")
        clear_screen()
        typing('''
              
    ╔═══════════════════════════════════════╗
    ║  >> TERIMA KASIH TELAH BERKUNJUNG <<  ║
    ╚═══════════════════════════════════════╝
              
''', 0.001)
        sys.exit()


# ===========================================================
# MAIN MENU
# ===========================================================
def main():
    while True:
        clear_screen()
        animasi_baris('''
                      
──────────────◆ Selamat datang di Formula ◆───────────────
 
                ⟦ Tentukan Pilihan Anda ⟧
                      
                    >>  1. Fisika  <<
                    >>  2. Kimia   <<
                    >>  3. Quiz    <<

<< 4. Keluar >>
                      
''', 0.05)

        try:
            pilihan = int(input("Tentukan pilihan anda [1-4]: "))
        except ValueError:
            print(invalid_error_msg)
            input("Enter...")
            continue

        if pilihan == 1:
            fisika()
        elif pilihan == 2:
            kimia()
        elif pilihan == 3:
            quiz()
        elif pilihan == 4:
            clear_screen()
            typing(f'''

    ╔═══════════════════════════════════════╗
    ║  >> TERIMA KASIH TELAH BERKUNJUNG <<  ║
    ╚═══════════════════════════════════════╝

''', speed=0.001)
            sys.exit()
        else:
            print(invalid_msg)
            input("Enter...")
            continue


# ===========================================================
# START PROGRAM
# ===========================================================
clear_screen()
print("WAIT FOR YOUR BEST EXPERINCE\n")
loading_bar()
clear_screen()
animasi_baris(opening_msg, 0.02)
input(f"{GOLD}Press Enter to continue...{RESET}")
main()