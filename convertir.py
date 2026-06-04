import base64

for archivo in ["foto1.jpg", "foto2.jpg"]:
    with open(archivo, "rb") as f:
        b64 = base64.b64encode(f.read()).decode()

    with open(archivo + ".txt", "w") as out:
        out.write(b64)

print("Listo")