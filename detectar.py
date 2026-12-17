import csv
from collections import defaultdict, deque


def detectar(eventos):
    janelas = defaultdict(deque)

    for tempo, servico, origem, conta, resultado in sorted(
        eventos, key=lambda e: int(e[0])
    ):
        t = int(tempo)
        fila = janelas[servico, origem]

        # Remove eventos com mais de 60 segundos
        while fila and t - fila[0][0] > 60:
            fila.popleft()

        anteriores = sum(c == conta for _, c in fila)
        distintas = {c for _, c in fila}
        alerta = None

        # Analisa falhas de autenticação
        if resultado == 'falha':
            fila.append((t, conta))

            if servico == 'SMB' and len(distintas) == 3 and conta not in distintas:
                alerta = 'falhas em quatro contas'

            elif servico in ('FTP', 'DVWA') and anteriores == 3:
                alerta = 'quatro falhas na mesma conta'

        # Analisa sucessos após falhas
        elif resultado == 'sucesso':
            if anteriores >= 4 or (
                servico == 'SMB'
                and len(distintas) >= 4
                and conta in distintas
            ):
                alerta = 'revisar sucesso após falhas'

        else:
            raise ValueError('Resultado desconhecido')

        if alerta:
            yield f'{t:3d}s | {servico:4} | {origem} | {conta} | {alerta}'


# Leitura dos eventos simulados
if __name__ == '__main__':
    with open('eventos.csv', encoding='utf-8', newline='') as arquivo:
        linhas = csv.reader(arquivo)
        next(linhas)

        for aviso in detectar(linhas):
            print(aviso)
