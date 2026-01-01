from flask import Flask, request, jsonify
from flask_cors import CORS

from core.letra_engine import analisar_emocao
from core.ritmo_engine import selecionar_ritmo
from core.tonalidade_engine import definir_tom
from core.melodia_engine import gerar_melodia
from core.harmonia_engine import gerar_harmonia
from voices.voice_generator import gerar_voz
from audio.synth_engine import sintetizar

app = Flask(__name__)
CORS(app)

@app.route("/gerar", methods=["POST"])
def gerar():
    dados = request.json

    letra = dados.get("letra", "").strip()
    if not letra:
        return jsonify({"erro": "Letra vazia"}), 400

    emocao = analisar_emocao(letra)
    bpm = selecionar_ritmo("pop")
    tom = definir_tom("C", "maior")

    melodia = gerar_melodia(tom, bpm)
    harmonia = gerar_harmonia(tom)
    voz = gerar_voz(letra, "neutra", emocao)

    musica = sintetizar(melodia, harmonia, voz)

    return jsonify({
        "status": "ok",
        "resultado": musica
    })

if __name__ == "__main__":
    app.run(port=5000, debug=True)
