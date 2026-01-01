from ui.screens.letra_screen import tela_letra
from core.letra_engine import analisar_emocao
from core.ritmo_engine import selecionar_ritmo
from core.tonalidade_engine import definir_tom
from core.melodia_engine import gerar_melodia
from core.harmonia_engine import gerar_harmonia
from voices.voice_generator import gerar_voz
from audio.synth_engine import sintetizar
from audio.exporters.mp3_exporter import exportar_mp3


def iniciar_aplicacao():
    print("🎵 Música Nova — MVP")

    letra = tela_letra()
    emocao = analisar_emocao(letra)

    bpm = selecionar_ritmo("pop")
    tom = definir_tom("C", "maior")

    melodia = gerar_melodia(tom, bpm)
    harmonia = gerar_harmonia(tom)
    voz = gerar_voz(letra, "neutra", emocao)

    musica = sintetizar(melodia, harmonia, voz)

    exportar_mp3(musica)
