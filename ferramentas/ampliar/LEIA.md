# Ampliar imagem 4x com IA (Real-ESRGAN, grátis, roda na CPU)
Instalar (1 vez por sessão):
```bash
python3 -m venv /root/upsc && /root/upsc/bin/pip install -q onnxruntime pillow numpy
mkdir -p /root/upsc/models && curl -sL -o /root/upsc/models/x4plus.onnx https://huggingface.co/julienkay/Real-ESRGAN-onnx/resolve/main/onnx/RealESRGAN_x4plus.onnx
```
Usar: `/root/upsc/bin/python ferramentas/ampliar/ampliar.py entrada.png saida_x4.png` (~2 min para 1280x720).
Use em miniaturas feitas de quadros de gameplay 720p. Não recorte fechado demais: mostre a cena mais aberta.
