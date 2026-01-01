import tkinter as tk
from core.letra_engine import analisar_emocao
from core.ritmo_engine import selecionar_ritmo
from core.tonalidade_engine import definir_tom
from core.melodia_engine import gerar_melodia
from core.harmonia_engine import gerar_harmonia
from voices.voice_generator import gerar_voz
from audio.synth_engine import sintetizar
from audio.exporters.mp3_exporter import exportar_mp3


def iniciar_gui():
    root = tk.Tk()
    root.title("Música Nova")
    root.geometry("800x600")
    root.configure(bg="#f4f6f8")

    # ===== TÍTULO =====
    titulo = tk.Label(
        root,
        text="🎵 Música Nova",
        font=("Arial", 20, "bold"),
        bg="#f4f6f8",
        fg="#2c3e50"
    )
    titulo.pack(pady=15)

    # ===== BLOCO LETRA =====
    frame_letra = tk.Frame(root, bg="#f4f6f8")
    frame_letra.pack(padx=20, pady=5, fill="x")

    tk.Label(
        frame_letra,
        text="Letra da música:",
        font=("Arial", 12, "bold"),
        bg="#f4f6f8"
    ).pack(anchor="w")

    texto = tk.Text(frame_letra, height=8, font=("Arial", 11))
    texto.pack(fill="x", pady=5)

    # ===== BOTÕES =====
    frame_botoes = tk.Frame(root, bg="#f4f6f8")
    frame_botoes.pack(pady=10)

    # ===== RESULTADO =====
    frame_resultado = tk.Frame(root, bg="#f4f6f8")
    frame_resultado.pack(padx=20, pady=10, fill="both", expand=True)

    tk.Label(
        frame_resultado,
        text="Resultado:",
        font=("Arial", 12, "bold"),
        bg="#f4f6f8"
    ).pack(anchor="w")

    resultado = tk.Text(
        frame_resultado,
        height=10,
        font=("Courier New", 10),
        bg="#ffffff",
        relief="solid",
        borderwidth=1
    )
    resultado.pack(fill="both", expand=True, pady=5)

    def gerar():
        letra = texto.get("1.0", tk.END).strip()
        if not letra:
            resultado.delete("1.0", tk.END)
            resultado.insert(tk.END, "⚠️ Digite uma letra para gerar a música.")
            return

        emocao = analisar_emocao(letra)
        bpm = selecionar_ritmo("pop")
        tom = definir_tom("C", "maior")

        melodia = gerar_melodia(tom, bpm)
        harmonia = gerar_harmonia(tom)
        voz = gerar_voz(letra, "neutra", emocao)

        musica = sintetizar(melodia, harmonia, voz)

        resultado.delete("1.0", tk.END)
        resultado.insert(tk.END, musica)

    def exportar():
        conteudo = resultado.get("1.0", tk.END).strip()
        if conteudo:
            exportar_mp3(conteudo)

    btn_gerar = tk.Button(
        frame_botoes,
        text="Gerar Música",
        command=gerar,
        bg="#3498db",
        fg="white",
        font=("Arial", 11, "bold"),
        width=15
    )
    btn_gerar.pack(side="left", padx=10)

    btn_exportar = tk.Button(
        frame_botoes,
        text="Exportar",
        command=exportar,
        bg="#2ecc71",
        fg="white",
        font=("Arial", 11, "bold"),
        width=15
    )
    btn_exportar.pack(side="left", padx=10)

    root.mainloop()
