# # ---------------------------------------------------LIBRERIE------------------------------------------------------------

import pygame
import random # usato per stelle meteoriti ec..
import time # non ancora utilizzato
import tkinter as tk   # aggiunto per il menu start

# -------------------------------------------------------------------------------------------------------------------------------------------------------








# ---------------------------------------------------MENU INIZIALE START------------------------------------------------------------

def start_game():
    root.destroy()   # chiude la finestra Tkinter
    # quando chiuso parte il gioco Pygame

root = tk.Tk() # crea la finestra iniziale 
root.title("Menu Meteor Swift") # titolo
root.geometry("800x600")  # larghezza x altezza in pixel
tk.Label(root, text="Benvenuto", font=("Tahoma", 47)).pack(pady=60) # tk.Label(root, text="Meteor Swift", font=("Comic sans MS", 48)).pack(pady=0) # sottotitolo
tk.Button(root, text="GIOCA", font=("Tahoma", 37), command=start_game).pack(pady=60) # pulsante start
root.mainloop() # il ciclo per tenere la finestra aperta

# -------------------------------------------------------------------------------------------------------------------------------------------------------











# # -------------------------------------------------FINESTRA------------------------------------------------------------

pygame.init()         # inizializzazione pygame

LARGHEZZA = 600       # larghezza finestra
ALTEZZA = 400         # altezza finestra 
schermo = pygame.display.set_mode((LARGHEZZA, ALTEZZA))    # setta la finestra con i dati dati
pygame.display.set_caption("swift meteor")                 # titolo/nome finestra

# -------------------------------------------------------------------------------------------------------------------------------------------------------







# # -------------------------------------------------CREA STELLE------------------------------------------------------------

NUM_STELLE = 25       # Numero di stelle
STELLE = []
for _ in range(NUM_STELLE):                   # ripete la creazione delle stelle per il numero indicato
    X = random.randint(0, LARGHEZZA)          # genera posizione casuale orizzontale per la stella
    Y = random.randint(0, ALTEZZA)            # genera posizione casuale verticale per la stella
    vel = random.uniform(0.5, 0.8)          # velocità casuale per ogni stella
    STELLE.append([X, Y, vel])                # salva posizione X, Y e velocità dentro la lista STELLE
    
# -------------------------------------------------------------------------------------------------------------------------------------------------------






# # -------------------------------------------------GIOCATORE------------------------------------------------------------

personaggio_x = LARGHEZZA // 2              # coordinata iniziale centrale 
personaggio_y = ALTEZZA - 50                # coordinata verticale fissa -50 vicino allo fine della finestra
personaggio_vel = 2.5                       # velocità movimento 5 frame ohgni volta che clicchi

# -------------------------------------------------------------------------------------------------------------------------------------------------------










# # -------------------------------------------------METEORITI------------------------------------------------------------

METEORITI = [] # lista meteoriti
for _ in range(5): # crea i meteoriti, numero meteoriti
    mx = random.randint(0, LARGHEZZA) # da una posizione orrizzontale casuale al meteorite 
    my = random.randint(-300, -40) # lo fa partire da sopra lo schermo, negativa posizione
    mvel = random.uniform(1, 1.3) # velocità del meteorite
    METEORITI.append([mx, my, mvel]) # aggiugne alla lista il meteorite
    
# -------------------------------------------------------------------------------------------------------------------------------------------------------








# # -------------------------------------------------FUNZIONAMENTO GENERALE------------------------------------------------------------


running = True            # inizio ciclo per finestra 

while running:            # finche' running e' true tutto verra' ripetuto

    for event in pygame.event.get():        # registra ogni click/evento eseguito 
        if event.type == pygame.QUIT:       # se clicchi x in alto a destra si ferma tutto 
            running = False                 # se lutente clicca x il ciclo si ferma
            
            
# -------------------------------------------------------------------------------------------------------------------------------------------------------







# # -------------------------------------------------COLORE SFONDO------------------------------------------------------------


    schermo.fill((10, 10, 40))              # colore sfondo
    
    
# -------------------------------------------------------------------------------------------------------------------------------------------------------










# # -------------------------------------------------SCRITTE------------------------------------------------------------


 # tolte per robe di privacy
    
    
# -------------------------------------------------------------------------------------------------------------------------------------------------------











# # -------------------------------------------------ANIMAZIONE STELLE------------------------------------------------------------


    for stella in STELLE:                          # per ogni stella salvata nella lista STELLE esegui il movimento e il disegno
        stella[1] += stella[2]                     # aumenta la coordinata Y usando la velocità per far scendere la stella verso il basso
        if stella[1] > ALTEZZA:                    # controlla se la stella ha superato il limite inferiore della finestra
            stella[1] = 0                          # riporta la stella nella parte superiore dello schermo
            stella[0] = random.randint(0, LARGHEZZA)   # genera una nuova posizione orizzontale casuale per farla riapparire in alto
    
        pygame.draw.circle(schermo, (255, 255, 255), (int(stella[0]), int(stella[1])), 2)   # disegna la stella usando le coordinate aggiornate
        
        
# -------------------------------------------------------------------------------------------------------------------------------------------------------













# # -------------------------------------------------METEORITI------------------------------------------------------------


    for m in METEORITI: # per ogni meteorite nella lista
        m[1] += m[2] # m1 verticale m2 orrizontale, quando aumenti m1 il meteorite va verso il basso
        if m[1] > ALTEZZA: # controlla se il meteorite è uscito dalla finestra cioe e arrivato in fondo 
            m[1] = random.randint(-200, -40) # lo riporta sopra in alto
            m[0] = random.randint(0, LARGHEZZA) # e gli rida una posizione casuale
        pygame.draw.rect(schermo, (250, 50, 50), (m[0], m[1], 12, 20)) # disegna il rettangolo (meteorite)
        
        
# -------------------------------------------------------------------------------------------------------------------------------------------------------








# # -------------------------------------------------SENSORI------------------------------------------------------------


        if abs(m[0] - personaggio_x) < 20 and abs(m[1] - personaggio_y) < 20: # controlla se il meteorite e vicino al giocatore
            running = False # finisce il ciclo del gioco e perdi spegni tutto
            
            
# -------------------------------------------------------------------------------------------------------------------------------------------------------











# # -------------------------------------------------EVENTI------------------------------------------------------------


    tasti = pygame.key.get_pressed()                                # registra una lista di tutti i tasti premuti per vedere se premo sinistra o destra
    if tasti[pygame.K_LEFT] and personaggio_x > 0:                  # controlla se la freccia sinistra e' premuta e se esce fuori dallo schermo
        personaggio_x -= personaggio_vel                            # se entrambe condizioni vere sposta il triangolo verso sinistra di x frame
    if tasti[pygame.K_RIGHT] and personaggio_x < LARGHEZZA:         # controlla se la freccia destra e' premuta e se esce fuori dallo schermo
        personaggio_x += personaggio_vel                            # se entrambe condizioni vere sposta il triangolo verso destra di x frame
        
        
# -------------------------------------------------------------------------------------------------------------------------------------------------------










# # -------------------------------------------------TRIANGOLO------------------------------------------------------------


    punti_tri = [                                               # lista tre coordinate che formano il triangolo
        (personaggio_x, personaggio_y),                         # 1-punta in alto
        (personaggio_x-15, personaggio_y+30),                   # 2-angolo in basso a sinistra
        (personaggio_x+15, personaggio_y+30)                    # 3-angolo in basso a destra
    ]
    pygame.draw.polygon(schermo, (144, 238, 144), punti_tri)          # disegna un triangolo pieno sulla finestra schermo usate coorinate di punti_tri
    
    

# -------------------------------------------------------------------------------------------------------------------------------------------------------











    pygame.display.update()         # Aggiorna lo schermo per mostrare tutto
pygame.quit() # chiude pygame


#CODICE V1 