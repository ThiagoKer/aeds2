# main.py
# Execução de experimentos e análise de desempenho

import time
import random
import string
import tracemalloc
import os

import pandas as pd
import matplotlib.pyplot as plt

from algoritmos import (
    forca_bruta,
    rabin_karp,
    kmp,
    boyer_moore,
    boyer_moore_horspool,
    boyer_moore_horspool_sunday
)

# -----------------------------
# Geração de dados
# -----------------------------
def gerar_texto(tamanho, alfabeto):
    return ''.join(random.choice(alfabeto) for _ in range(tamanho))


def gerar_padrao(texto, tamanho, muitas_ocorrencias):
    if muitas_ocorrencias:
        pos = random.randint(0, len(texto) - tamanho)
        return texto[pos:pos + tamanho]
    return gerar_texto(tamanho, string.ascii_letters)


# -----------------------------
# Geração de gráficos
# -----------------------------
def gerar_graficos(df):
    plt.figure(figsize=(10, 6))

    for algoritmo in df["Algoritmo"].unique():
        dados = df[df["Algoritmo"] == algoritmo]
        plt.plot(
            dados["Tamanho_Texto"],
            dados["Tempo_s"],
            label=algoritmo
        )

    plt.title("Tempo de Execução por Algoritmo")
    plt.xlabel("Tamanho do Texto")
    plt.ylabel("Tempo (s)")
    plt.legend()
    plt.grid(True)

    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    caminho = os.path.join(BASE_DIR, "tempo_execucao.png")

    plt.savefig(caminho, dpi=300, bbox_inches="tight")
    plt.show()
    plt.close()

    print(f"Gráfico salvo em: {caminho}")


# -----------------------------
# MAIN
# -----------------------------
def main():
    algoritmos = {
        "Forca_Bruta": forca_bruta,
        "Rabin_Karp": rabin_karp,
        "KMP": kmp,
        "Boyer_Moore": boyer_moore,
        "Horspool": boyer_moore_horspool,
        "Sunday": boyer_moore_horspool_sunday
    }

    tamanhos_texto = [
        ("Pequeno", 1_000),
        ("Medio", 100_000),
        ("Grande", 1_000_000)
    ]

    tamanhos_padrao = [
        ("Curto", 4),
        ("Longo", 30)
    ]

    ocorrencias = [
        ("Poucas", False),
        ("Muitas", True)
    ]

    alfabetos = [
        ("Pequeno", "ABCD"),
        ("Grande", string.ascii_letters + string.digits)
    ]

    resultados = []

    for nome_txt, tam_txt in tamanhos_texto:
        for nome_pad, tam_pad in tamanhos_padrao:
            for nome_occ, muitas in ocorrencias:
                for nome_alf, alfabeto in alfabetos:

                    texto = gerar_texto(tam_txt, alfabeto)
                    padrao = gerar_padrao(texto, tam_pad, muitas)

                    for nome_alg, algoritmo in algoritmos.items():
                        tracemalloc.start()
                        inicio = time.perf_counter()

                        posicoes = algoritmo(texto, padrao)

                        tempo = time.perf_counter() - inicio
                        memoria = tracemalloc.get_traced_memory()[1]
                        tracemalloc.stop()

                        resultados.append({
                            "Algoritmo": nome_alg,
                            "Classe_Texto": nome_txt,
                            "Tamanho_Texto": tam_txt,        # NUMÉRICO (importante!)
                            "Classe_Padrao": nome_pad,
                            "Tamanho_Padrao": tam_pad,
                            "Ocorrencias": nome_occ,
                            "Alfabeto": nome_alf,
                            "Tempo_s": tempo,
                            "Memoria_bytes": memoria,
                            "Qtd_Ocorrencias": len(posicoes)
                        })

    df = pd.DataFrame(resultados)

    print(df.head())

    df.to_csv("resultados_busca_padroes.csv", index=False)
    gerar_graficos(df)


if __name__ == "__main__":
    main()