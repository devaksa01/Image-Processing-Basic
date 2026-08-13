Bedain dulu nih, di python ada yang namanya list, sedangkan yang akan saya bahas adalah array. Array adalah kumpulan elemen yang setipe dan disimpen berurutan di memori, sedangkan list adalah kumpulan elemen yang bisa berbeda tipe dan tidak disimpan berurutan di memori. Tapi cara penulisannya kurang lebih sama atau mirip-mirip, terutama di python, jadi sementara anggap aja sama dulu.
## Shape Array

- 1D
Ambil contoh list berikut:
```python
img = [1,2,3]
```
list di atas memiliki shape (3, ) karna cuman ada 1 baris berisi 3 elemen, tanpa ada list lagi di dalamnya. 

Array/list seperti ini disebut 1 dimensi (1D).

Cara akses: 
`img[index elemen]`

- 2D
Ambil contoh list berikut:
```python
img = [
	[1,2,3],
	[4,5,6]
]
```
list di atas memiliki shape (2, 3), karna kalau dilihat, membentuk 2 baris dan 3 kolom, atau lebih tepatnya, jika dikupas dari yang paling luar ada 2 elemen, yaitu list `[1,2,3]` dan `[4,5,6]` (posisi paling luar ini disebut axis-0), yang masing-masing berisi 3 elemen `1,2,3` dan `4,5,6` (posisi ke 2 dari luar ini disebut axis-1).

Array ini disebut 2 dimensi (2D).

Cara akses:
`img[index elemen axis-0][index elemen axis-1]`

- 3D / Axis-2
Ambil contoh list berikut:
```python
img = [
	[ 
		[1,2,3], 
		[4,5,6] 
	],
	[ 
		[7,8,9], 
		[10,11,12] 
	]
]
```
list di atas memiliki shape (2, 2, 3), karna jika dikupas dari yang paling luar ada 2 list (axis-0), di dalam masing-masing list terdapat 2 list lagi (axis-1), dan di dalam masing-masing list ada 3 elemen (contoh `1,2,3`) di posisi ke 3 dari luar ini disebut axis-2. 

Array ini disebut 3 dimensi (3D).

Cara akses:
`img[index elemen axis-0][index elemen axis-1][index elemen axis-2]`

## Hubungannya dengan gambar

- Gambar berwarna
Gambar berwarna direpresentasikan sebagai array angka tipe uint8 (unsigned int 8 bit yang bernilai 0-255) dengan shape (Height, Width, Channels) atau (H, W, N), masing-masingnya menggambarkan 1 pixel. Channels menyatakan ada berapa channel warna, biasanya 3, yaitu (R,G,B), merepresentasikan intensitas masing-masing warna di pixel tersebut.

Contoh kita punya gambar 2x2 pixel dengan 3 channel warna (R,G,B), maka shapenya adalah (2,2,3):
```python
img = [
	[ [255,0,0], [0,255,0] ],
	[ [0,0,255], [255,0,0] ]
]
```

Pada representasi gambar di atas, dapat dilihat bahwa array `img[0][0]` menyatakan pixel pertama di pojok kiri atas gambar berwarna merah, dan `img[0][1]` menyatakan pixel kedua di pojok kanan atas gambar berwarna hijau, dst.

- Grayscale
Untuk gambar hitam-putih, representasinya berbeda, arraynya berbentuk (H,W), tanpa channel warna, masing-masing elemen di dalam axis-1 merepresentasikan intensitas kecerahan pada pixel di posisi tersebut.
contoh:

```python
img = [
	[0,50,150,200,255],
	[20,50,60,80,125]
]
```
