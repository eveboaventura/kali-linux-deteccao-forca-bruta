import unittest
from detectar import detectar


class TestDetector(unittest.TestCase):
    def eventos(self, tempos, servico='FTP'):
        return [[t, servico, 'A', 'C01', 'falha'] for t in tempos]

    # Verifica o intervalo de 60 segundos
    def test_limite(self):
        self.assertEqual(
            len(list(detectar(self.eventos([60, 0, 1, 2])))), 1
        )
        self.assertFalse(
            list(detectar(self.eventos([61, 0, 1, 2])))
        )

    # Verifica a separação entre serviços, origens e contas
    def test_separacao(self):
        for campo in (1, 2, 3):
            dados = self.eventos(range(4), 'DVWA')
            dados[-1][campo] = 'FTP' if campo == 1 else 'X'
            self.assertFalse(list(detectar(dados)))

    # Verifica falhas em diferentes contas SMB
    def test_smb(self):
        dados = self.eventos(range(4), 'SMB')
        self.assertFalse(list(detectar(dados)))

        for i, linha in enumerate(dados):
            linha[3] = str(i)

        self.assertEqual(len(list(detectar(dados))), 1)

    # Verifica sucesso após várias falhas
    def test_sucesso(self):
        dados = self.eventos(range(5))
        dados[-1][-1] = 'sucesso'
        self.assertIn('revisar', list(detectar(dados))[1])


if __name__ == '__main__':
    unittest.main()
