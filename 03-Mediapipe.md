Mediapipe mengharapkan gambar dengan format channel rgb plus metadata special dari mediapipenya sendiri, maka np.array biasa harus diubah ke mp.Image. Contoh:
```python
...
mp_frame = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)

...
```

- Mediapipe landmarks, ngehasilin apa?
Ambil contoh hand landmarker, landmarks yang dihasilin berisi x dan y dengan rentang 0-1.0 dari posisi frame asli, 0 = tepi kiri, 1.0 = tepi kanan. Jadi harus dikaliin dulu sama width dan height asli frame. Contoh:

```python
...

real_x = landmarks.x * frame.shape[1]
real_y = landmarks.y * frame.shape[0] 

// ingat, bentuk frame itu (H, W), H dulu baru W

...
```
