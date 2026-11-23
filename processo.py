class Processo:
    def __init__(self, pid, ci, surtos):
        self.pid = pid                    # Identificador do processo (1, 2, 3...)
        self.ci = ci                      # Ciclo de clock de chegada
        self.surtos = surtos            # Lista: [TCPU1, TES1, TCPU2, ...]
        
        self.indice_atual = 0             # Começa no primeiro surto (CPU)
        self.tempo_restante = surtos[0]  # Tempo que falta no surto atual
        self.estado = "NOVO"              # NOVO, PRONTO, EXECUTANDO, BLOQUEADO, FINALIZADO
        
        # Campos para as métricas do relatório
        self.tempo_primeira_execucao = None
        self.tempo_termino = None

    def __repr__(self):
        return f"P{self.pid} (CI={self.ci}, Estado={self.estado}, Restante={self.tempo_restante})"

    
    
    
    def avancar_surtos(self):
        self.indice_atual += 1
        if self.indice_atual < len(self.surtos):
            self.tempo_restante = self.surtos[self.indice_atual]
            return True
        else:
            self.estado = "FINALIZADO"
            self.tempo_restante = 0
            return False
    

    def tempo_resposta(self):

        pass


if __name__ == "__main__":
    p1 = Processo(pid=1, ci=0, surtos=[3, 9, 5, 15, 2])
    print(p1)
