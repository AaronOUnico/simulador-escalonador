from processo import Processo

def carregar_processos(caminho_arquivo):
    processos = []
    pid_atual = 1

    arquivo = open(caminho_arquivo, "r", encoding="utf-8")

    for linha in arquivo:
        linha = linha.strip()
        if not linha:
            continue

        #Separa o ciclo de chegada dos surtos
        parte_ci, parte_surtos = linha.split(":")
        ci = int(parte_ci.strip())

        surtos = []
        for valor in parte_surtos.split(","):
            surtos.append(int(valor.strip()))

        novo_processo = Processo(pid = pid_atual, ci = ci, surtos = surtos)
        processos.append(novo_processo)
        pid_atual += 1


    # Agora a garantia de que a lista esteja ordenada por ordem de chegada (ci)
    
    processos.sort(key =lambda p: p.ci)
    return processos

# Primeiro a chegar, primeiro a ser servido   
def escalonador_fcfs(lista_processos):
    clock = 0 
    total_processos = len(lista_processos)

    #cópia da lista para controlar quem ainda vai chjegar
    nao_chegaram = list(lista_processos)
    fila_prontos = []
    bloqueados = []
    finalizados = []
    executando = None

    while len(finalizados) < total_processos:
        while nao_chegaram and nao_chegaram[0].ci == clock:
            proc = nao_chegaram.pop(0)
            proc.estado = "PRONTO"
            fila_prontos.append(proc)

        #se a CPU estiver livr, o próximo da fila será escolhido
        if executando is None and fila_prontos:
            executando = fila_prontos.pop(0)
            executando.estado = "EXECUTANDO"
            if executando.tempo_primeira_execucao is None:
                executando.tempo_primeira_execucao = clock
            print(f"[Ciclo {clock}] P{executando.pid} assumiu a CPU")

        #Semrpe que um processo é bloqueado ele sai da CPU e ddeixa outro usá-la
        #Um ciclo de clock é incrementado e esse processo vai ao fim da fila
        ainda_bloqueados = []
        for proc in bloqueados:
            proc.tempo_restante -= 1
            if proc.tempo_restante == 0:
                proc.avancar_surtos()
                proc.estado = "PRONTO"
                fila_prontos.append(proc)
            else:
                ainda_bloqueados.append(proc)
                bloqueados = ainda_bloqueados
        bloqueados = ainda_bloqueados

        if executando is not None:
            executando.tempo_restante -= 1
            if executando.tempo_restante == 0:
                tem_proxima = executando.avancar_surtos()
                if tem_proxima:
                    executando.estado = "BLOQUEADO"
                    bloqueados.append(executando)
                else:
                    executando.tempo_termino = clock + 1
                    finalizados.append(executando)
                    print(f"[Ciclo {clock + 1}] P{executando.pid} finalizou")
                executando = None
        clock += 1
    return finalizados, clock
def escalonador_round_robin(lista_processos, quantum):
    clock = 0 
    total_processos = len(lista_processos)

    #cópia da lista para controlar quem ainda vai chjegar
    nao_chegaram = list(lista_processos)
    fila_prontos = []
    bloqueados = []
    finalizados = []
    executando = None
    quantum_restantes = quantum
    while len(finalizados) < total_processos:
        while nao_chegaram and nao_chegaram[0].ci == clock:
            proc = nao_chegaram.pop(0)
            proc.estado = "PRONTO"
            fila_prontos.append(proc)

        #se a CPU estiver livr, o próximo da fila será escolhido
        if executando is None and fila_prontos:
            #pega o primeiro da lista de prontos
            executando = fila_prontos.pop(0)
            executando.estado = "EXECUTANDO"
            #Registra primeira execução
            if executando.tempo_primeira_execucao is None:
                executando.tempo_primeira_execucao = clock
            print(f"[Ciclo {clock}] P{executando.pid} assumiu a CPU")

        #Semrpe que um processo é bloqueado ele sai da CPU e ddeixa outro usá-la
        #Um ciclo de clock é incrementado e esse processo vai ao fim da fila
        ainda_bloqueados = []
        for proc in bloqueados:
            proc.tempo_restante -= 1
            if proc.tempo_restante == 0:
                proc.avancar_surtos()
                proc.estado = "PRONTO"
                fila_prontos.append(proc)
            else:
                ainda_bloqueados.append(proc)
                bloqueados = ainda_bloqueados
        bloqueados = ainda_bloqueados

         
        if executando is not None:
            executando.tempo_restante -= 1
            quantum_restantes -= 1

            if executando.tempo_restante == 0:
                quantum_restantes = quantum

                tem_proxima = executando.avancar_surtos()

                if tem_proxima:
                    executando.estado = "BLOQUEADO"
                    bloqueados.append(executando)
                else:
                    executando.tempo_termino = clock + 1
                    finalizados.append(executando)
                    print(f"[Ciclo {clock + 1}] P{executando.pid} finalizou")

                executando = None

            elif quantum_restantes == 0:
                executando.estado = "PRONTO"
                fila_prontos.append(executando)

                quantum_restantes = quantum
                executando = None
                
                    
        clock += 1
    return finalizados, clock
if __name__ == '__main__':
    while True:
        print("Simulador de escalonamento de processos:")
        print("Digite a opção que deseja testar o escalonador:")
        print("1 - Escalonamento por FSFC")
        print("2 - Escalonamento por Round robin")
        print("3 - Encerrar programa")
        
        opcao = input("Opção:")
        finalizados = []
        tempo_total = 0
        
        if opcao == "1":
            processos = carregar_processos("entrada.txt")
            finalizados, tempo_total = escalonador_fcfs(processos)

           
        elif opcao == "2":
             processos = carregar_processos("entrada.txt")
             finalizados, tempo_total = escalonador_round_robin(processos, 5)
        elif opcao == "3":
            print("Programa finalizado")
            break
        else:
           print( "opção inválida")
        print("\n--- Resultados (FCFS) ---")
        tempos_resposta = []
        for p in finalizados:
            resp = p.tempo_primeira_execucao - p.ci
            tempos_resposta.append(resp)
            print(f"P{p.pid}: Chegada={p.ci}, 1ª Exec={p.tempo_primeira_execucao}, Término={p.tempo_termino}, Resp={resp}")

        vazao = len(finalizados) / tempo_total
        media_resposta = sum(tempos_resposta) / len(tempos_resposta)
        print(f"Tempo total: {tempo_total} ciclos | Vazão: {vazao:.4f} proc/ciclo | Resp. Médio: {media_resposta:.2f}")

