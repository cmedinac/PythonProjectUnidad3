from flask import Flask, render_template, request

app = Flask(__name__)
app.config["SECRET_KEY"] = "clave_segura"
@app.route('/')
def index():
    return render_template("index.html")


# ----------------- EJERCICIO 1 -----------------
@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    if request.method == "POST":
        try:
            n1 = float(request.form.get("nota1"))
            n2 = float(request.form.get("nota2"))
            n3 = float(request.form.get("nota3"))
            asistencia = float(request.form.get("asistencia"))
        except:
            return render_template("ejercicio1.html", error="Todos los valores deben ser numéricos.")

        # Validaciones de rango
        for nota in (n1, n2, n3):
            if nota < 10 or nota > 70:
                return render_template("ejercicio1.html", error="Las notas deben estar entre 10 y 70.")

        if asistencia < 0 or asistencia > 100:
            return render_template("ejercicio1.html", error="La asistencia debe estar entre 0 y 100.")

        promedio = (n1 + n2 + n3) / 3
        estado = "APROBADO" if promedio >= 40 and asistencia >= 75 else "REPROBADO"

        resultado = f"Promedio: {round(promedio,2)} - Asistencia: {asistencia}% - Estado: {estado}"
        return render_template("ejercicio1.html", resultado=resultado)

    return render_template("ejercicio1.html")


# ----------------- EJERCICIO 2 -----------------
@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    if request.method == "POST":
        nom1 = request.form.get("nombre1", "").strip()
        nom2 = request.form.get("nombre2", "").strip()
        nom3 = request.form.get("nombre3", "").strip()

        if not nom1 or not nom2 or not nom3:
            return render_template("ejercicio2.html", error="Debe ingresar los 3 nombres.")

        if len({nom1, nom2, nom3}) < 3:
            return render_template("ejercicio2.html", error="Los nombres deben ser diferentes.")

        mayor = max([nom1, nom2, nom3], key=len)

        return render_template("ejercicio2.html", resultado=f"El nombre con más caracteres es: {mayor} El nombre tiene: {len(mayor)} caracteres.")

    return render_template("ejercicio2.html")


if __name__ == "__main__":
    app.run(debug=True)