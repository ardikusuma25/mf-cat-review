# Notes — One-Star Review, Written by the Cat

## Contest task (in my own words)
Write a single piece of text and save it to `/output/entry.txt`. The text is the funniest one-star
review a house cat could write about its owner's work-from-home setup. Target length: about 20 words.
Gate: UTF-8 text, between 1 and 130 characters, not blank/whitespace only, one line.

## Judging criteria
- A clearly unmistakable cat voice, with complaints only a cat would make.
- Funny on the first read; the humour comes from one real comedic idea, not from a list of gripes.
- Typical cat business front and centre: keyboard, boxes, laps, mealtimes, being ignored.
- Concrete home-office detail: the chair, video calls, the keyboard, the desk.
- Every word earns its place; a sharp opening and a closing that lands.

## My line candidates
1. One star. I ordered breakfast at six. It is noon. He has attended four meetings about nothing. I have attended none. He was not even on the calls.
2. One star. The box arrived on day one. Inside was a keyboard. He sits on it for nine hours; I sit on him for none. Breakfast is at seven, allegedly.
3. One star. He has been talking to a screen since breakfast o'clock. The chair is warm but he never leaves it. My bowl is not warm. It is empty. Unacceptable.

## Decision
Use the winning line exactly, as it is the strongest fit for the criteria (sharp "One star." opening,
a real comedic idea — the owner gets coffee and stand-ups while the cat gets only promises — and a
deadpan closing punch):

One star. Breakfast was due at seven. It is now nine. He has had three coffees and two stand-ups. I have had promises.

## Catatan peninjauan
Hasil uji (`MAKEFUN_OUTPUT_DIR=/tmp/cat-out python3 main.py`, dua kali, dan sekali lagi setelah main.py diberi docstring):
keluaran byte-identik setiap kali, 119 byte termasuk newline akhir (118 karakter isi), satu baris, UTF-8,
tidak kosong. Lolos gerbang kontes dengan sisa 12 karakter.

Penilaian jujur entri ini sebagai ulasan bintang satu dari seekor kucing:
- **Apakah lucu?** Cukup, dalam kelas deadpan: "I have had promises" memang pukulan yang mendarat dan
  "Breakfast was due at seven. It is now nine." langsung membangun si kucing sebagai makhluk yang
  mengukur dunia dengan jam makan. Kekuatannya ada di satu ide, sesuai kriteria.
- **Apakah tepat sasaran?** Sebagian. Suara kucingnya kuat di kalimat mari dan penutup, tapi "three coffees
  and two stand-ups" lebih terasa keluhan karyawan/istri daripada kucing — kata "stand-ups" rapi, tetapi
  sedikit kaku untuk mulut kucing. Bisnis khas kucing (keyboard, kotak, pangkuan, diabaikan) hanya hadir
  lewat implikasi "promises", tidak muncul secara eksplisit seperti yang diminta kriteria.
- **Risiko penilaian juri:** sedang. Kalau juri menilai "klarifikasi suara kucing" dan "detail kantor rumah
  yang khas" secara ketat, entri ini mungkin kalah dari entri yang langsung menempatkan kucing di atas
  keyboard atau di rapat video. Humornya halus, bukan tawa langsung, jadi bergantung pada selera juri.
- **Kecocokan bukti:** panjang, format, dan determinisme keluaran aman. Baris `main.py` tidak diubah.
