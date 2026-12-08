from flask import Flask, render_template_string, request

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Mi Página en Flask</title>
    <style>
        body {
            font-family: system-ui, sans-serif;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            margin: 0;
            background-color: #f4f4f9;
            color: #333;
        }
        .tarjeta {
            background: white;
            padding: 2rem;
            border-radius: 10px;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
            text-align: center;
            max-width: 400px;
            width: 90%;
        }
        input {
            padding: 0.6rem;
            width: 70%;
            border: 1px solid #ccc;
            border-radius: 5px;
            margin-bottom: 1rem;
        }
        button {
            padding: 0.6rem 1.2rem;
            background-color: #2563eb;
            color: white;
            border: none;
            border-radius: 5px;
            cursor: pointer;
        }
        button:hover {
            background-color: #1d4ed8;
        }
    </style>
</head>
<body>
    <div class="tarjeta">
        <h1>{{ mensaje }}</h1>
        <form method="POST">
            <input type="text" name="nombre" placeholder="Escribe tu nombre" required>
            <br>
            <button type="submit">Saludar</button>
        </form>
    </div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def inicio():
    mensaje = "¡Bienvenido a mi primera página con Flask!"
    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        if nombre:
            mensaje = f"¡Hola, {nombre}! Qué bueno verte por aquí."
    return render_template_string(HTML, mensaje=mensaje)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)