import os

def localizar_arquivos_grandes(diretorio_raiz, tamanho_minimo_mb=100):
    tamanho_minimo_bytes = tamanho_minimo_mb * 1024 * 1024

    print(f"Buscando arquivos maiores que {tamanho_minimo_mb} MB em: {diretorio_raiz}\n")

    for pasta_atual, subpastas, arquivos in os.walk(diretorio_raiz):
        for arquivo in arquivos:
            caminho_completo = os.path.join(pasta_atual, arquivo)

            try:

                tamanho_arquivo = os.path.getsize(caminho_completo)
                if tamanho_arquivo > tamanho_minimo_bytes:
                    tamanho_mb = tamanho_arquivo / (1024 * 1024)
                    print(f"[{tamanho_mb:.2f} MB] - {caminho_completo}")

            except (PermissionError, OSError):
                continue

localizar_arquivos_grandes("C:\\Users", tamanho_minimo_mb=500)
