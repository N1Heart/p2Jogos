import pygame


pygame.init()


screen = pygame.display.set_mode((1280, 720))
running = True
clock = pygame.time.Clock() # Controla a velocidade do jogo (FPS)


COR_BOLA = (0, 255, 0)
COR_CAMINHO = (200, 55, 0)
COR_CHAVE = (0, 0, 255)


# --- DEFINIÇÃO DOS LABIRINTOS (Fases) ---
# Labirinto 1 (O seu mapa original)
labirinto_1 = [
    pygame.Rect(50, 50, 1180, 20), pygame.Rect(50, 650, 1180, 20),
    pygame.Rect(50, 50, 20, 620), pygame.Rect(1210, 50, 20, 620),
    pygame.Rect(200, 50, 20, 250), pygame.Rect(200, 300, 300, 20),
    pygame.Rect(350, 150, 20, 150), pygame.Rect(500, 150, 20, 300),
    pygame.Rect(200, 450, 200, 20), pygame.Rect(350, 450, 20, 120),
    pygame.Rect(650, 300, 400, 20), pygame.Rect(800, 150, 20, 150),
    pygame.Rect(950, 50, 20, 150), pygame.Rect(650, 450, 20, 200),
    pygame.Rect(800, 450, 300, 20), pygame.Rect(950, 450, 20, 120),
]


# Labirinto 2 (Um mapa totalmente novo, com caminhos diferentes)
labirinto_2 = [
    pygame.Rect(50, 50, 1180, 20), pygame.Rect(50, 650, 1180, 20),
    pygame.Rect(50, 50, 20, 620), pygame.Rect(1210, 50, 20, 620),
    # Paredes internas diferentes da fase 1
    pygame.Rect(50, 200, 1000, 20),
    pygame.Rect(250, 350, 1000, 20),
    pygame.Rect(50, 500, 1000, 20),
]


labirinto_3 = [
    pygame.Rect(50, 50, 1180, 20), pygame.Rect(50, 650, 1180, 20),
    pygame.Rect(50, 50, 20, 620), pygame.Rect(1210, 50, 20, 620),
    
    # Paredes internas
    pygame.Rect(200, 200, 400, 20), pygame.Rect(800, 200, 300, 20),
    pygame.Rect(350, 400, 500, 20), pygame.Rect(200, 550, 300, 20),
    pygame.Rect(200, 200, 20, 200), pygame.Rect(600, 50, 20, 150),
    pygame.Rect(800, 200, 20, 200), pygame.Rect(1000, 400, 20, 250),
    pygame.Rect(500, 400, 20, 150), pygame.Rect(700, 550, 200, 20)
]

labirinto_4 = [
    pygame.Rect(50, 50, 1180, 20), pygame.Rect(50, 650, 1180, 20),
    pygame.Rect(50, 50, 20, 620), pygame.Rect(1210, 50, 20, 620),
    
    # Paredes internas
    pygame.Rect(300, 150, 20, 400), pygame.Rect(960, 150, 20, 400),
    pygame.Rect(300, 150, 200, 20), pygame.Rect(780, 150, 200, 20),
    pygame.Rect(300, 550, 200, 20), pygame.Rect(780, 550, 200, 20),
    pygame.Rect(630, 250, 20, 200), pygame.Rect(500, 350, 280, 20),
    pygame.Rect(450, 250, 20, 100), pygame.Rect(810, 350, 20, 100)
]

labirinto_5 = [
    pygame.Rect(50, 50, 1180, 20), pygame.Rect(50, 650, 1180, 20),
    pygame.Rect(50, 50, 20, 620), pygame.Rect(1210, 50, 20, 620),
    
    # Paredes internas
    pygame.Rect(150, 50, 20, 400), pygame.Rect(300, 150, 20, 400),
    pygame.Rect(450, 50, 20, 400), pygame.Rect(600, 150, 20, 400),
    pygame.Rect(750, 50, 20, 400), pygame.Rect(900, 150, 20, 400),
    pygame.Rect(1050, 50, 20, 500), pygame.Rect(150, 550, 150, 20),
    pygame.Rect(300, 150, 150, 20), pygame.Rect(450, 550, 150, 20),
    pygame.Rect(600, 150, 150, 20), pygame.Rect(750, 550, 150, 20),
    pygame.Rect(900, 150, 150, 20)
]


labirinto_6 = [
    pygame.Rect(50, 50, 1180, 20), pygame.Rect(50, 650, 1180, 20),
    pygame.Rect(50, 50, 20, 620), pygame.Rect(1210, 50, 20, 620),
    
    # Paredes internas
    pygame.Rect(250, 150, 780, 20), pygame.Rect(1010, 150, 20, 400),
    pygame.Rect(250, 530, 780, 20), pygame.Rect(250, 250, 20, 300),
    pygame.Rect(250, 250, 600, 20), pygame.Rect(830, 250, 20, 200),
    pygame.Rect(400, 430, 450, 20), pygame.Rect(400, 350, 20, 100),
    pygame.Rect(400, 350, 200, 20)
]

# Juntamos todas as fases em uma lista mãe
fase_atual = 0 
fases = [labirinto_1, labirinto_2, labirinto_3, labirinto_4, labirinto_5, labirinto_6]

# --- CONFIGURAÇÃO DA CHAVE ---
# Lista com as posições da chave para cada fase
posicoes_chaves = [
    pygame.Rect(1100, 600, 30, 30), # Posição na fase 1
    pygame.Rect(100, 600, 30, 30),  # Posição na fase 2
    pygame.Rect(1100, 600, 30, 30), # Posição na fase 3
    pygame.Rect(1100, 600, 30, 30), # Posição na fase 4
    pygame.Rect(100, 600, 30, 30),  # Posição na fase 5
    pygame.Rect(1100, 600, 30, 30)  # Posição na fase 6 (pode ser a mesma da fase 1 ou diferente)
]
chave = posicoes_chaves[fase_atual]


# --- VARIÁVEIS DO JOGADOR ---
X_INICIAL = 120
Y_INICIAL = 120
x = X_INICIAL
y = Y_INICIAL
raio = 15
velocidade = 5 # Velocidade ajustada para rodar bem a 60 FPS

fonte = pygame.font.SysFont(None, 50)

tempo_inicial = pygame.time.get_ticks()
tempo_limite = 3

def desenhar_cronometro():
    tempo_passado = (pygame.time.get_ticks() - tempo_inicial) // 1000
    tempo_restante = max(0, tempo_limite - tempo_passado)

    texto = fonte.render(f"Tempo: {tempo_restante}", True, "white")
    screen.blit(texto, (10, 60))
    
while running:
    clock.tick(60) # Garante que o jogo rode a 60 quadros por segundo
   
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
           
    teclas = pygame.key.get_pressed()        
           
    if teclas[pygame.K_w]:
        y -= velocidade
    if teclas[pygame.K_s]:
        y += velocidade
    if teclas[pygame.K_a]:
        x -= velocidade
    if teclas[pygame.K_d]:
        x += velocidade


    # Cria o retângulo virtual da bola
    bola_rect = pygame.Rect(x - raio, y - raio, raio * 2, raio * 2)

    # Verifica se o tempo acabou
    tempo_passado = (pygame.time.get_ticks() - tempo_inicial) // 1000

    if tempo_passado >= tempo_limite:
        x, y = X_INICIAL, Y_INICIAL
        tempo_inicial = pygame.time.get_ticks()

    # --- COLISÃO COM AS PAREDES DA FASE ATUAL ---
    for barra in fases[fase_atual]:
        if bola_rect.colliderect(barra):
            x, y = X_INICIAL, Y_INICIAL
            tempo_inicial = pygame.time.get_ticks()
            break

    # --- COLISÃO COM A CHAVE (MUDANÇA DE FASE) ---
    if bola_rect.colliderect(chave):
        fase_atual += 1

        if fase_atual < len(fases):
            chave = posicoes_chaves[fase_atual]
            x, y = X_INICIAL, Y_INICIAL
            tempo_inicial = pygame.time.get_ticks()
        else:
            print("Parabéns! Você fechou todos os labirintos!")
            running = False

    # --- DESENHOS NA TELA ---
    screen.fill("black")

    for barra in fases[fase_atual]:
        pygame.draw.rect(screen, COR_CAMINHO, barra)

    pygame.draw.rect(screen, COR_CHAVE, chave)

    pygame.draw.circle(screen, COR_BOLA, (int(x), int(y)), raio)

    texto_fase = fonte.render(f"Fase: {fase_atual + 1}", True, "white")
    screen.blit(texto_fase, (10, 10))

    desenhar_cronometro()

    pygame.display.flip()

pygame.quit()
