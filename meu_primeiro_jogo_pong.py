import pygame
import sys

pygame.init()

relogio = pygame.time.Clock()

largura_tela = 800
altura_tela = 600
tela = pygame.display.set_mode((largura_tela, altura_tela))
pygame.display.set_caption("Pong")

placar_jogador1 = 0
placar_jogador2 = 0
fonte = pygame.font.Font(None, 74)

PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)

bola = pygame.Rect(largura_tela / 2 - 10, altura_tela / 2 - 10, 20, 20)
jogador1 = pygame.Rect(10, altura_tela / 2 - 50, 15, 100)
jogador2 = pygame.Rect(largura_tela - 25, altura_tela / 2 - 50, 15, 100)

velocidade_jogador2 = 6
velocidade_jogador1 = 5

velocidade_bola_x = 6
velocidade_bola_y = 6

rodando = True
while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_UP]:
        jogador2.y -= velocidade_jogador2
    if teclas[pygame.K_DOWN]:
        jogador2.y += velocidade_jogador2

    if jogador2.top <= 0:
        jogador2.top = 0
    if jogador2.bottom >= altura_tela:
        jogador2.bottom = altura_tela

    if jogador1.centery > bola.centery + 8:
        jogador1.y -= velocidade_jogador1
    if jogador1.centery < bola.centery - 8:
        jogador1.y += velocidade_jogador1

    if jogador1.top <= 0:
        jogador1.top = 0
    if jogador1.bottom >= altura_tela:
        jogador1.bottom = altura_tela

    bola.x += velocidade_bola_x
    bola.y += velocidade_bola_y

    if bola.top <= 0 or bola.bottom >= altura_tela:
        velocidade_bola_y *= -1

    if bola.colliderect(jogador2):
        velocidade_bola_x *= -1
        bola.right = jogador2.left

    if bola.colliderect(jogador1):
        velocidade_bola_x *= -1
        bola.left = jogador1.right

    if bola.left <= 0:
        placar_jogador2 += 1
        bola.center = (largura_tela / 2, altura_tela / 2)
        velocidade_bola_x *= -1

    if bola.right >= largura_tela:
        placar_jogador1 += 1
        bola.center = (largura_tela / 2, altura_tela / 2)
        velocidade_bola_x *= -1

    tela.fill(PRETO)

    texto_p1 = fonte.render(str(placar_jogador1), True, BRANCO)
    tela.blit(texto_p1, (largura_tela / 4,20))

    texto_p2 = fonte.render(str(placar_jogador2), True, BRANCO)
    tela.blit(texto_p2, (largura_tela * 3 / 4,20))

    pygame.draw.rect(tela, BRANCO, jogador1)
    pygame.draw.rect(tela, BRANCO, jogador2)
    pygame.draw.ellipse(tela, BRANCO, bola)

    pygame.display.flip()

    relogio.tick(60)

pygame.quit()
print("Jogo encerrado.")
sys.exit()