import tkinter as tk
import threading
import pygame
import sys
from pygame import mixer
import piano_lists as pl  # Mantenha o módulo piano_lists que você já usa

# --- PARTE TKINTER / UI inicial ---

class HomePage(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.build_ui()

    def build_ui(self):
        header = tk.Frame(self, bg="#111", height=60)
        header.pack(side="top", fill="x")
        lbl = tk.Label(header, text="Piano", fg="white", bg="#111", font=("Arial", 20, "bold"))
        lbl.pack(padx=20, pady=10)

        nav = tk.Frame(self, bg="#222")
        nav.pack(side="top", fill="x")
        btn = tk.Button(nav, text="Piano", fg="white", bg="#222", bd=0,
                        activebackground="#444", command=lambda: self.menu_action("Piano"))
        btn.pack(side="left", padx=10, pady=5)

        hero = tk.Frame(self, bg="#f0f0f0", height=200)
        hero.pack(fill="x")
        lbl_hero = tk.Label(hero, text="Bem-vindo ao Meu Jogo", font=("Arial", 24), bg="#f0f0f0")
        lbl_hero.pack(pady=20)
        lbl_instr = tk.Label(hero, text="Pressione ENTER para iniciar", font=("Arial", 14), bg="#f0f0f0")
        lbl_instr.pack(pady=10)
        # Foca o frame para capturar eventos de teclado
        self.bind_all('<Return>', lambda event: self.on_entrar_click())

        footer = tk.Frame(self, bg="#111", height=40)
        footer.pack(side="bottom", fill="x")
        lbl_footer = tk.Label(footer, text="2025, Jogo para melhorar suas habilidade",
                              fg="#ccc", bg="#111")
        lbl_footer.pack(pady=10)

    def menu_action(self, name):
        print("Menu clicado:", name)

    def on_entrar_click(self):
        print("Botão Entrar clicado!")
        self.parent.withdraw()
        run_game()

def start_tk():
    root = tk.Tk()
    root.title("Página Inicial em Python")
    root.geometry("800x600")
    home = HomePage(root)
    home.pack(fill="both", expand=True)
    root.mainloop()

# --- PARTE PYGAME / jogo de piano (adaptado) ---

def run_game():
    pygame.init()
    mixer.init()
    pygame.mixer.set_num_channels(50)

    font = pygame.font.Font('assets/Terserah.ttf', 48)
    medium_font = pygame.font.Font('assets/Terserah.ttf', 28)
    small_font = pygame.font.Font('assets/Terserah.ttf', 16)
    real_small_font = pygame.font.Font('assets/Terserah.ttf', 10)
    fps = 60
    timer = pygame.time.Clock()
    WIDTH = 52 * 35
    HEIGHT = 400
    screen = pygame.display.set_mode([WIDTH, HEIGHT])

    white_sounds = []
    black_sounds = []
    active_whites = []
    active_blacks = []
    left_oct = 4
    right_oct = 5

    left_hand = pl.left_hand
    right_hand = pl.right_hand
    piano_notes = pl.piano_notes
    white_notes = pl.white_notes
    black_notes = pl.black_notes
    black_labels = pl.black_labels

    # carregar sons
    for i in range(len(white_notes)):
        path = f'assets/notes/{white_notes[i]}.wav'
        white_sounds.append(mixer.Sound(path))
    for i in range(len(black_notes)):
        path = f'assets/notes/{black_notes[i]}.wav'
        black_sounds.append(mixer.Sound(path))

    pygame.display.set_caption("Pete's Python Piano")

    def draw_piano(whites, blacks):
        white_rects = []
        for i in range(52):
            rect = pygame.draw.rect(screen, 'white', [i * 35, HEIGHT - 300, 35, 300], 0, 2)
            white_rects.append(rect)
            pygame.draw.rect(screen, 'black', [i * 35, HEIGHT - 300, 35, 300], 2, 2)
            key_label = small_font.render(white_notes[i], True, 'black')
            screen.blit(key_label, (i * 35 + 3, HEIGHT - 20))

        skip_count = 0
        last_skip = 2
        skip_track = 2
        black_rects = []
        for i in range(36):
            rect = pygame.draw.rect(screen, 'black',
                                     [23 + (i * 35) + (skip_count * 35), HEIGHT - 300, 24, 200], 0, 2)
            for q in range(len(blacks)):
                if blacks[q][0] == i:
                    if blacks[q][1] > 0:
                        pygame.draw.rect(screen, 'green',
                                         [23 + (i * 35) + (skip_count * 35), HEIGHT - 300, 24, 200], 2, 2)
                        blacks[q][1] -= 1

            key_label = real_small_font.render(black_labels[i], True, 'white')
            screen.blit(key_label, (25 + (i * 35) + (skip_count * 35), HEIGHT - 120))
            black_rects.append(rect)
            skip_track += 1
            if last_skip == 2 and skip_track == 3:
                last_skip = 3
                skip_track = 0
                skip_count += 1
            elif last_skip == 3 and skip_track == 2:
                last_skip = 2
                skip_track = 0
                skip_count += 1

        for i in range(len(whites)):
            if whites[i][1] > 0:
                j = whites[i][0]
                pygame.draw.rect(screen, 'green', [j * 35, HEIGHT - 100, 35, 100], 2, 2)
                whites[i][1] -= 1

        return white_rects, black_rects, whites, blacks

    def draw_hands(r_oct, l_oct, r_hand, l_hand):
        # código da função draw_hands
        pass

    def draw_title_bar():
        instruction_text = medium_font.render('Up/Down Arrows Change Left Hand', True, 'black')
        screen.blit(instruction_text, (WIDTH - 500, 10))
        instruction_text2 = medium_font.render('Left/Right Arrows Change Right Hand', True, 'black')
        screen.blit(instruction_text2, (WIDTH - 500, 50))
        img = pygame.transform.scale(pygame.image.load('assets/logo.png'), [150, 150])
        screen.blit(img, (-20, -30))
        title_text = font.render('Python Programmable Piano!', True, 'white')
        screen.blit(title_text, (298, 18))
        title_text2 = font.render('Python Programmable Piano!', True, 'black')
        screen.blit(title_text2, (300, 20))

    run = True
    while run:
        timer.tick(fps)
        screen.fill('gray')
        white_keys, black_keys, active_whites, active_blacks = draw_piano(active_whites, active_blacks)
        draw_hands(right_oct, left_oct, right_hand, left_hand)
        draw_title_bar()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                black_key = False
                for i in range(len(black_keys)):
                    if black_keys[i].collidepoint(event.pos):
                        black_sounds[i].play(0, 1000)
                        black_key = True
                        active_blacks.append([i, 30])
                for i in range(len(white_keys)):
                    if white_keys[i].collidepoint(event.pos) and not black_key:
                        white_sounds[i].play(0, 3000)
                        active_whites.append([i, 30])
            if event.type == pygame.TEXTINPUT:
                pass
            if event.type == pygame.KEYDOWN:
                pass

        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    start_tk = threading.Thread(target=start_tk)
    start_tk.start()
