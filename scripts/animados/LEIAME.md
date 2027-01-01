# Vídeos animados

- `render.js <html> <pasta_frames> <segundos>`: renderiza quadros 1080x1920 a 30 fps com Playwright.
- Narração: Piper TTS offline (voz pt_BR-faber-medium, baixada do Hugging Face rhasspy/piper-voices), um arquivo por cena em `<tema>_narracao/sN.txt`, com números escritos por extenso. O edge-tts não funciona aqui porque o proxy não aceita WebSocket.
- Tempos das cenas e legendas em `<tema>_timing.json`; o HTML recebe esse JSON no lugar de `__TIMING__`.
- Montagem: `ffmpeg -framerate 30 -i f%05d.jpg -i narr.wav -c:v libx264 -pix_fmt yuv420p -c:a aac -af loudnorm=I=-16:TP=-1.5 -shortest`.
