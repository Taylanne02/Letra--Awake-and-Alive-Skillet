import os
import time
from rich import print
import pygame

def limpar_tela():
    """Limpa o terminal, funciona em Windows, Linux e macOS."""
    os.system('cls' if os.name == 'nt' else 'clear')

letras = [ #Arrumar letra 
    {'pt': 'Eu estou em guerra ', 'en': "I'm at war ", 'delay': 21.0, 'nova_linha': True},
    {'pt': 'com o mundo e eles', 'en': 'with the world and they', 'delay': 1.6},
    {'pt': '\nTentam me puxar ', 'en': '\nTry to pull me ', 'delay': 1.8},
    {'pt': 'para a escuridão', 'en': 'into the dark', 'delay': 1.2},
    
    {'pt': '', 'en': '', 'delay': 1.5, 'nova_linha': True}, #a frase anterior fica 1.5 segundos na tela
    
    {'pt': 'Eu luto ', 'en': 'I struggle ', 'delay': 0.5}, #os 0.5 segundos fez ele entrar mais rapido
    {'pt': 'para encontrar minha fé', 'en': 'to find my faith', 'delay': 0.8},
    {'pt': '\nEnquanto escorrego ', 'en': "\nAs I'm slippin' from ", 'delay': 1.8},
    {'pt': 'de Seus braços ', 'en': "Your arms", 'delay': 0.8},
    {'pt': '', 'en': '', 'delay': 1.8, 'nova_linha': True},
    {'pt': 'Está ficando mais difícil ', 'en': "It's getting harder ", 'delay': 0.0},
    {'pt': 'ficar acordado', 'en': 'to stay awake', 'delay': 1.2},
    {'pt': '\nE minha força ', 'en': '\nAnd my strength ', 'delay': 1.8},
    {'pt': 'está se esvaindo rápido', 'en': 'is fading fast', 'delay': 0.5},
    
    {'pt': '\nVocê sopra em mim, ', 'en': '\nYou breathe into me, ', 'delay': 2.5, 'nova_linha': True},
    {'pt': 'finalmente', 'en': 'finally', 'delay': 3.0},
    #Arrumar tempo de tela das letras daqui pra baixo
    {'pt': 'Eu estou acordado! ', 'en': "I'm awake! ", 'delay': 1.5, 'nova_linha': True},
    {'pt': 'Estou vivo!', 'en': "I'm alive!", 'delay': 1.5},
    {'pt': '\nAgora eu sei ', 'en': '\nNow I know ', 'delay': 1.8},
    {'pt': 'no que acredito no meu interior', 'en': 'what I believe inside', 'delay': 0.8},
    {'pt': '\nAgora é a minha vez, ', 'en': "\nNow it's my time, ", 'delay': 2.5},
    {'pt': 'eu farei o que eu quero,', 'en': "I'll do what I want,", 'delay': 2.5},
    {'pt': '\nPois esta é a minha vida!', 'en': "'Cause this is my life!", 'delay': 2},
    {'pt': '', 'en': '', 'delay': 1.2, 'nova_linha': True},
    {'pt': 'Aqui(Bem aqui), ', 'en': 'Right here, ', 'delay': 0.0},
    {'pt': 'Agora(Agora),', 'en': 'right now,','delay': 1},
    {'pt': '\nEu me mantenho firme ', 'en': "\nI'll stand my ground ", 'delay': 1.5},
    {'pt': 'e ', 'en': 'and ', 'delay': 1.2},
    {'pt': 'nunca recuarei', 'en': "never back down!", 'delay': 1.2}, #arrumar tempo
    {'pt': '\nEu sei no que eu acredito no meu interior! ', 'en': "I know what I believe inside! ", 'delay': 2.5},
    {'pt': '\nEu estou acordado! ', 'en': "I'm awake! ", 'delay': 2},
    {'pt': 'Estou vivo!', 'en': "I'm alive!", 'delay': 1.5},
]

# Configuração da música
pygame.mixer.init()
pygame.mixer.music.load("Awake and Alive.mp3") 

linha_atual_pt = ""
linha_atual_en = ""

limpar_tela()
print("[bold yellow]Skillet - Awake and Alive[/bold yellow]")
print("\nSolozinho 😎🎸...")

pygame.mixer.music.play()

for trecho in letras:
    time.sleep(trecho['delay'])

    if trecho.get('nova_linha'):
        linha_atual_pt = ""
        linha_atual_en = ""

    linha_atual_pt += trecho['pt']
    linha_atual_en += trecho['en']

    
    limpar_tela()
    print(f"[bold cyan]{linha_atual_pt}[/bold cyan]")
    print(f"[bold green]{linha_atual_en}[/bold green]")

print("\n\n[bold cyan]Fim das legendas, curtindo o resto da música...[/bold cyan]")


while pygame.mixer.music.get_busy():
    time.sleep(1)

print("\n\n[bold green]Fim da Música![/bold green]")