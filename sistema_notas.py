import monitor_keyboard
import threading

# Variavel para controlar o termino do monitoramento
monitor_finalizado = threading.Event()

# Define uma lista para armazenamento das notas informadas pelo usuario
array_notas = []

print("---------------------------------------------------------------------")
print("---   SEJA BEM VINDO AO SISTEMA PARA CALCULAR A MEDIA DE ALUNOS   ---")
print("---------------------------------------------------------------------")

# Função que é responsável por calcular a média do aluno e retornar a situação atual dele com base nas notas informadas e gravadas no array array_notas
# Também pergunta ao usuário ao final da lógica se ele gostaria de continuar calculando para que a execução do sistema não seja dado stop e continue o
# fluxo de execução
def calcular_media(array_nota):
    soma = 0
    # Itera por cada item informado no array e faz a soma
    # armazenando na var soma
    for nota in array_nota:
        soma += nota
    
    # armazena a média aritmética geral
    media = soma / len(array_nota)
    # Se a media for maior que 7 "aprovado" se não "reprovado"
    if media > 7: 
        situacao = "APROVADO"
    else: 
        situacao = "REPROVADO"

    # exibe no prompt as informações da lógica executada contendo as notas informadas a média e a situação
    print(f"As notas inseridas são {array_nota} !")
    print(f"A média desse aluno {media: .2f}") # Imprime o valor da média com formatação de duas casas decimais
    print(f"A situação do aluno {situacao}")

    # pergunta ao usuário se ele deseja ou não continuar calculando, caso informado N ou n se S ou s informado retorna True boolean, o código para de ser executado
    continuar = input("Deseja continuar calculando? (S/N) ")
    if continuar == 's' or continuar == 'S':
        return True
    else:
        return False

# Define todo o fluxo geral de execução do sistema, criando uma thread para monitoramento do teclado, 
# caso o usuário pressione ESC + Enter o sistema para de inserir as notas no array_notas
def iniciar_processo():
    # Inicia a thread de monitoramento do teclado
    thread_monitor = threading.Thread(target=monitor_keyboard.monitorar_teclado, args=(monitor_finalizado,))
    thread_monitor.start()

    while not monitor_finalizado.is_set():
        try:
            nota = float(input("\nDigite uma nota (Pressione ESC e em seguida ENTER para continuar): "))
            array_notas.append(nota)
        except ValueError:
            print("\nPor favor insira somente números.")

    # # Aguarda a thread de monitoramento finalizar completamente
    thread_monitor.join()

# inicia o estágio inicial da aplicação na primeira execução
iniciar_processo()

if len(array_notas) > 2:
    # Se o usuário quiser continuar calculando médias o fluxo da aplicação se reinicia
    if calcular_media(array_nota=array_notas):
        array_notas = []
        monitor_finalizado.clear()
        iniciar_processo()
        calcular_media(array_nota=array_notas)
else:
    print("Para realizar o cálculo da média aritmética é necessário " \
    "ter informado ao menos 2 notas")