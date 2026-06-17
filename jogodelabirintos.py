import pygame
import random

pygame.init()
pygame.font.init()

screen = pygame.display.set_mode((1280, 720))
running = True
clock = pygame.time.Clock()  # Controla a velocidade do jogo (FPS)

fonte_hud = pygame.font.SysFont("Arial", 24, bold=True)

COR_BOLA = (0, 255, 0)
COR_CAMINHO = (200, 55, 0)
COR_CHAVE = (0, 0, 255)
COR_FUNDO = (0, 0, 0)
COR_TEXTO = (255, 255, 255)


# --- DEFINIÇÃO DOS LABIRINTOS (Fases) ---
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
    pygame.Rect(150, 50, 20, 500), pygame.Rect(300, 150, 20, 500),
    pygame.Rect(450, 50, 20, 500), pygame.Rect(600, 150, 20, 500),
    pygame.Rect(750, 50, 20, 500), pygame.Rect(900, 150, 20, 500),
    pygame.Rect(1050, 50, 20, 500),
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
fases = [labirinto_1, labirinto_2, labirinto_3, labirinto_4, labirinto_5, labirinto_6]
fase_atual = 0

# --- CONFIGURAÇÃO DA CHAVE ---
posicoes_chaves = [
    pygame.Rect(1100, 600, 30, 30),  # Posição na fase 1
    pygame.Rect(100, 600, 30, 30),   # Posição na fase 2
    pygame.Rect(1100, 600, 30, 30),  # Posição na fase 3
    pygame.Rect(1100, 600, 30, 30),  # Posição na fase 4
    pygame.Rect(1100, 100, 30, 30),  # Posição na fase 5
    pygame.Rect(480, 395, 30, 30)    # Posição na fase 6
]
chave = posicoes_chaves[fase_atual].copy()


# --- VARIÁVEIS DO JOGADOR ---
X_INICIAL = 120
Y_INICIAL = 120
x = X_INICIAL
y = Y_INICIAL
raio = 15
VELOCIDADE_BASE = 5
velocidade = VELOCIDADE_BASE


# --- FONTES, CRONÔMETRO, PONTUAÇÃO E GAME OVER ---
fonte = pygame.font.SysFont(None, 50)
fonte_game_over = pygame.font.SysFont(None, 90, bold=True)

tempo_inicial = pygame.time.get_ticks()
tempo_limite = 30

pontos = 0
game_over = False


def desenhar_cronometro(tempo_restante):
    texto = fonte.render(f"Tempo: {tempo_restante}", True, "white")
    screen.blit(texto, (10, 60))


def desenhar_pontuacao(pontos_atuais):
    texto = fonte.render(f"Pontos: {pontos_atuais}", True, "white")
    screen.blit(texto, (10, 110))


def desenhar_game_over(pontos_atuais):
    # Camada escura semi-transparente por cima de tudo
    overlay = pygame.Surface((1280, 720), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 180))
    screen.blit(overlay, (0, 0))

    texto_titulo = fonte_game_over.render("GAME OVER", True, (255, 60, 60))
    screen.blit(texto_titulo, texto_titulo.get_rect(center=(640, 300)))

    texto_pontos = fonte.render(f"Pontuação final: {pontos_atuais}", True, "white")
    screen.blit(texto_pontos, texto_pontos.get_rect(center=(640, 380)))

    texto_dica = fonte.render("Pressione R para reiniciar", True, "white")
    screen.blit(texto_dica, texto_dica.get_rect(center=(640, 440)))


MODIFICADORES = [
    "normal",
    "normal",
    "turbo",
    "lento",
    "nevoa_de_guerra",
    "chave_fantasma",
    "controles_invertidos",
    "paredes_invisiveis",
    "tremor_de_tela",
]

NOMES_EXIBIDOS = {
    "normal": "Normal",
    "turbo": "Velocidade Turbo",
    "lento": "Movimento Lento",
    "nevoa_de_guerra": "Névoa de Guerra",
    "chave_fantasma": "Chave Fantasma",
    "controles_invertidos": "Controles Invertidos",
    "paredes_invisiveis": "Paredes Invisíveis",
    "tremor_de_tela": "Tremor de Tela",
}

modificador_atual = "normal"
contador_chave_fantasma = 0
INTERVALO_CHAVE_FANTASMA = 450  # frames entre teleportes
RAIO_VISAO_NEVOA = 160


def obter_velocidade(modificador):
    if modificador == "turbo":
        return VELOCIDADE_BASE * 1.8
    elif modificador == "lento":
        return VELOCIDADE_BASE * 0.5
    return VELOCIDADE_BASE


def gerar_posicao_valida(lista_paredes, largura=30, altura=30, tentativas=200):
    """Sorteia uma posição dentro da área jogável que não colida com nenhuma parede."""
    for _ in range(tentativas):
        nx = random.randint(70, 1280 - 70 - largura)
        ny = random.randint(70, 720 - 70 - altura)
        candidato = pygame.Rect(nx, ny, largura, altura)
        if not any(candidato.colliderect(parede) for parede in lista_paredes):
            return candidato
    # Se não achar nada em "tentativas" tentativas, devolve a posição original da fase
    return posicoes_chaves[fase_atual].copy()


def iniciar_nova_fase():
    """Sorteia uma nova fase e um novo modificador de comportamento."""
    global fase_atual, chave, modificador_atual, velocidade, contador_chave_fantasma

    fase_atual = random.randint(0, len(fases) - 1)
    chave = posicoes_chaves[fase_atual].copy()
    modificador_atual = random.choice(MODIFICADORES)
    velocidade = obter_velocidade(modificador_atual)
    contador_chave_fantasma = 0


# Sorteia o primeiro modificador antes do jogo começar
iniciar_nova_fase()

# Valores usados na primeira renderização antes do loop calculá-los de novo
offset_x, offset_y = 0, 0
tempo_restante = tempo_limite


while running:
    clock.tick(60)  # Garante que o jogo rode a 60 quadros por segundo

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # --- REINICIAR O JOGO APÓS O GAME OVER ---
        if event.type == pygame.KEYDOWN and game_over and event.key == pygame.K_r:
            x, y = X_INICIAL, Y_INICIAL
            pontos = 0
            tempo_inicial = pygame.time.get_ticks()
            game_over = False
            iniciar_nova_fase()

    # --- TODA A LÓGICA DO JOGO SÓ RODA SE NÃO FOR GAME OVER ---
    if not game_over:
        teclas = pygame.key.get_pressed()

        # --- MOVIMENTO (com suporte a controles invertidos) ---
        sinal = -1 if modificador_atual == "controles_invertidos" else 1

        if teclas[pygame.K_w]:
            y -= velocidade * sinal
        if teclas[pygame.K_s]:
            y += velocidade * sinal
        if teclas[pygame.K_a]:
            x -= velocidade * sinal
        if teclas[pygame.K_d]:
            x += velocidade * sinal

        # Cria o retângulo virtual da bola
        bola_rect = pygame.Rect(x - raio, y - raio, raio * 2, raio * 2)

        # --- CRONÔMETRO: condição de parada quando o tempo zera ---
        tempo_passado = (pygame.time.get_ticks() - tempo_inicial) // 1000
        tempo_restante = max(0, tempo_limite - tempo_passado)

        if tempo_restante <= 0:
            game_over = True

        # --- COLISÃO COM AS PAREDES DA FASE ATUAL (paredes sempre matam) ---
        for barra in fases[fase_atual]:
            if bola_rect.colliderect(barra):
                x, y = X_INICIAL, Y_INICIAL  # Reseta posição ao morrer
                break

        # --- COMPORTAMENTO: CHAVE FANTASMA (teleporta periodicamente) ---
        if modificador_atual == "chave_fantasma":
            contador_chave_fantasma += 1
            if contador_chave_fantasma >= INTERVALO_CHAVE_FANTASMA:
                chave = gerar_posicao_valida(fases[fase_atual], chave.width, chave.height)
                contador_chave_fantasma = 0

        # --- COLISÃO COM A CHAVE: PONTO, RESETA O CRONÔMETRO E TROCA DE FASE ---
        if bola_rect.colliderect(chave):
            pontos += 1
            tempo_inicial = pygame.time.get_ticks()  # cronômetro volta pra 30
            iniciar_nova_fase()

        # --- CALCULA TREMOR DE TELA (se ativo) ---
        if modificador_atual == "tremor_de_tela":
            offset_x = random.randint(-6, 6)
            offset_y = random.randint(-6, 6)
        else:
            offset_x = 0
            offset_y = 0

    # --- DESENHOS NA TELA (continuam acontecendo mesmo no game over,
    #     pra deixar o cenário visível por baixo do aviso) ---
    screen.fill(COR_FUNDO)

    cor_parede_atual = COR_FUNDO if modificador_atual == "paredes_invisiveis" else COR_CAMINHO
    for barra in fases[fase_atual]:
        pygame.draw.rect(
            screen,
            cor_parede_atual,
            barra.move(offset_x, offset_y),
        )

    pygame.draw.rect(screen, COR_CHAVE, chave.move(offset_x, offset_y))

    pygame.draw.circle(
        screen,
        COR_BOLA,
        (int(x) + offset_x, int(y) + offset_y),
        raio,
    )

    # --- COMPORTAMENTO: NÉVOA DE GUERRA ---
    if modificador_atual == "nevoa_de_guerra":
        cor_chave_transparencia = (1, 1, 1)
        nevoa = pygame.Surface((1280, 720))
        nevoa.fill((0, 0, 0))
        nevoa.set_colorkey(cor_chave_transparencia)
        pygame.draw.circle(
            nevoa,
            cor_chave_transparencia,
            (int(x) + offset_x, int(y) + offset_y),
            RAIO_VISAO_NEVOA,
        )
        screen.blit(nevoa, (0, 0))

    # --- HUD: modificador ativo, cronômetro e pontuação ---
    texto = fonte_hud.render(
        f"Modificador: {NOMES_EXIBIDOS[modificador_atual]}", True, COR_TEXTO
    )
    screen.blit(texto, (20, 15))

    desenhar_cronometro(tempo_restante)
    desenhar_pontuacao(pontos)

    # --- AVISO DE GAME OVER ---
    if game_over:
        desenhar_game_over(pontos)

    pygame.display.flip()

pygame.quit()