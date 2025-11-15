from flask import Flask, render_template
app = Flask(__name__)

@app.route('/')
def dashboard():
    # --- Dados fictícios ---
    acessos_semana = [120, 95, 130, 80, 150, 200, 175]
    reconhecimentos_dia = [50, 70, 65, 90, 110, 95, 130]
    tempo_uso = [40, 35, 20, 5]
    objetos = {"Garrafa": 30, "Celular": 20, "Cadeira": 15, "Livro": 10, "Mesa": 25}
    total_reconhecimentos = 2350
    acertos = 95
    erros = 5

    return render_template(
        'dashboard.html',
        acessos_semana=acessos_semana,
        reconhecimentos_dia=reconhecimentos_dia,
        tempo_uso=tempo_uso,
        objetos=objetos,
        total_reconhecimentos=total_reconhecimentos,
        acertos=acertos,
        erros=erros
    )

if __name__ == "__main__":
    app.run(debug=True)

