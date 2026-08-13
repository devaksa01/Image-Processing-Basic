OpenCV, atau lebih spesifiknya opencv-python itu generate frame yang shape arraynya (H, W, 3) dengan format channel warna (B,G,R) dan bukan (R,G,B).

Jika ingin diubah ke format channel warna (R,G,B), harus pake cv.cvtColor(frame, cv.COLOR_BGR2RGB)

misal:

```python
import cv2 as cv

cap = cv.VideoCapture(0)
while True:
	ret, frame = cap.read()
	rgb_frame  = cv.cvtColor(frame, cv.COLOR_BGR2RGB)
	if cv.waitKey(1) & 0xFF == ord('q'):
		break
```

disini, `cap.read()` akan menghasilkan np.ndarray atau numpy array.

- cv.polylines dan cv.polyfill butuh shape (N, 1, 2) dalam konteks mediapipe landmarker
Mediapipe landmarker seperti hand landmarker itu menghasilkan landmarks dalam bentuk (x, y, z) atau yang biasa kita ambil hanya (x, y) nya saja, untuk dicari posisi x dan y relatif ke frame nya. Singkatnya, hasil-hasil landmarks tadi kalau dikumpulkan akan membentuk array (N, 2), contoh:

```python
// bentuk (N, 2) atau dalam konteks ini (3,2)
hasil_landmark = [ [10,50], [30,70], [80,120] ]
```
sedangkan cv.polylines dan cv.polyfill butuh array dalam bentuk (N, 1, 2), maka harus di reshape dulu ke bentuk tersebut. Caranya:
```python
reshaped = hasil_landmark.reshape(-1, 1, 2)
// -1 disini artinya suruh fungsi untuk cari tahu sendiri N nya berapa
```