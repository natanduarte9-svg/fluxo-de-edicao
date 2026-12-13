import sys, numpy as np, onnxruntime as ort
from PIL import Image
inp, out = sys.argv[1], sys.argv[2]
s = ort.InferenceSession('/root/upsc/models/x4plus.onnx', providers=['CPUExecutionProvider'])
im = np.asarray(Image.open(inp).convert('RGB'), np.float32) / 255.
H, W, _ = im.shape; T, P = 192, 16; R = np.zeros((H * 4, W * 4, 3), np.float32)
for y in range(0, H, T):
    for x in range(0, W, T):
        y0, x0 = max(0, y - P), max(0, x - P); y1, x1 = min(H, y + T + P), min(W, x + T + P)
        t = im[y0:y1, x0:x1].transpose(2, 0, 1)[None]
        o = s.run(None, {'input': t})[0][0].transpose(1, 2, 0)
        oy, ox = (y - y0) * 4, (x - x0) * 4; h, w = min(T, H - y) * 4, min(T, W - x) * 4
        R[y * 4:y * 4 + h, x * 4:x * 4 + w] = o[oy:oy + h, ox:ox + w]
    print(y, flush=True)
Image.fromarray((np.clip(R, 0, 1) * 255 + .5).astype(np.uint8)).save(out)
