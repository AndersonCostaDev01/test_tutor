import pgzrun
from pgzero.builtins import Actor
import random
import time

WIDTH = 560
HEIGHT = 560

PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)
VERMELHO = (255, 0, 0)


alien = Actor('alien')
alien.pos = WIDTH / 2, HEIGHT - 100
alien_vel_y = 0
GRAVITY = 0.5
JUMP_POWER = -10


projetiles = []


proximo_tiro = 0


mensagem = ""
iniciar = False
musica = True
game_over = False

botao_iniciar_pos = (WIDTH / 2, HEIGHT / 4 - 40)
botao_musica_pos = (WIDTH / 2, HEIGHT / 4)
botao_sair_pos = (WIDTH / 2, HEIGHT / 4 + 40)

botao_iniciar = Rect(botao_iniciar_pos[0] - 50, botao_iniciar_pos[1] - 20, 100, 40)
botao_musica = Rect(botao_musica_pos[0] - 50, botao_musica_pos[1] - 20, 100, 40)
botao_sair = Rect(botao_sair_pos[0] - 50, botao_sair_pos[1] - 20, 100, 40)

mouse_x = WIDTH / 2

def draw():
    screen.fill(PRETO)

    if musica:
        sounds.eep.play()
        sounds.eep.set_volume(0.2)
    else:
        sounds.eep.stop()
    
    if not iniciar:
        # Menu
        screen.draw.text('Seja bem-vindo ao jogo', (WIDTH / 2 - 120, HEIGHT / 2 - 250),
                         color=BRANCO, fontsize=30)
        screen.draw.text('Iniciar', (botao_iniciar.left + 10, botao_iniciar.top + 10), color=BRANCO, fontsize=25)
        screen.draw.text('Musica', (botao_musica.left + 10, botao_musica.top + 10), color=BRANCO, fontsize=25)
        screen.draw.text('Sair', (botao_sair.left + 10, botao_sair.top + 10), color=BRANCO, fontsize=25)
        if mensagem:
            screen.draw.text(mensagem, (WIDTH / 2 - 100, HEIGHT - 50), color=VERMELHO, fontsize=25)
        if musica:
            screen.draw.text('Musica ligada', (WIDTH - 120, HEIGHT - 20), color=BRANCO, fontsize=25)
        else:
            screen.draw.text('Musica desligada', (WIDTH - 120, HEIGHT - 20), color=BRANCO, fontsize=25)
        alien.draw()
    else:
        # Gameplay
        if game_over:
            screen.draw.text("Game Over!", (WIDTH / 2 - 100, HEIGHT / 2), color=VERMELHO, fontsize=50)            
        else:
            alien.draw()
            for proj in projetiles:
                screen.draw.filled_rect(proj, VERMELHO)


def update():
    global alien_vel_y, projetiles, proximo_tiro, game_over
    
    if iniciar and not game_over:
        
        alien.x = mouse_x
        
        
        alien.y += alien_vel_y
        alien_vel_y += GRAVITY

     
        if alien.y > HEIGHT - 100:
            alien.y = HEIGHT - 100
            alien_vel_y = 0

    
        tempo_atual = time.time()
        if tempo_atual > proximo_tiro:
            novo_proj = Rect(random.randint(0, WIDTH-30), 0, 30, 30)
            projetiles.append(novo_proj)
            proximo_tiro = tempo_atual + random.uniform(2, 8)

     
        for proj in projetiles:
            proj.y += 5  


        projetiles = [p for p in projetiles if p.y < HEIGHT]

        
        for proj in projetiles:
            if alien.colliderect(proj):
                game_over = True

def on_mouse_down(pos):
    global mensagem, iniciar, musica, alien_vel_y

    if not iniciar:
        if botao_iniciar.collidepoint(pos):
            iniciar = not iniciar
        elif botao_musica.collidepoint(pos):
            musica = not musica
        elif botao_sair.collidepoint(pos):
            pgzrun.quit()
    else:
        if not game_over and alien.y >= HEIGHT - 100:
            
            alien_vel_y = JUMP_POWER

def on_mouse_move(pos):
    global mouse_x
    mouse_x = pos[0]  

pgzrun.go()
