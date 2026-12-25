from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def carta():
    datos = {
        "para": "Para ti mi bebe hermoso",
        "titulo": "¡Feliz Navidad!",
        "lineas": [
            "Queria desearte feliz navidad y recordarte lo mucho que significas para mi.",
            "que recuerdes siempre que te amo y le das sentido a mi vida.",
            "cada dia que paso contigo es una aventura completa y me gusta que sea asi.",
            "eres la persona mas importante y quiero que sepas que siempre estare a tu lado.",
            "y siempre lo ecuerdes asi, ya somos una familia y soy muy feliz contigo.",
            "ya tenemos una navidad mas juntos y espero que sean muchas mas, te amo con todo mi corazon.",
            "lo siento si aveces parece que te olvido o te hago sentir que eres una persona cualquiera.",
            "en verdad no es asi, tu eres lo mas importante para mi y si, me acostumbro a que estes alli",
            "y dejo de ser especial de verdad lo siento, solo me siento tranquilo contigo y no dejo de amarte.",
            "estamos a unos dias de estar un año mas juntos y siento que cada vez te amo mucho mas.",
            "y que cada dia que pasa me siento mas feliz de tenerte a mi lado.",
            "te amooo y feliz navidad mi NATHUCHOO."
        ],
        "firma": "Con todo mi amor, tu novio que te ama mucho.",
        "foto": "foto_nuestra.jpg",
        "muneco": "muneco_pixel.jpg",
    }
    return render_template("index.html", **datos)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)