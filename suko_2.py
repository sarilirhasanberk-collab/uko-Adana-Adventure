import pygame
import sys
import random

# --- BAŞLANGIÇ AYARLARI ---
pygame.init()
GENISLIK, YUKSEKLIK = 600, 800
ekran = pygame.display.set_mode((GENISLIK, YUKSEKLIK))
pygame.display.set_caption("ŞÜKO 2: KOZAN FİRARI (HEDEF 1000 PUAN)")
saat = pygame.time.Clock()

# --- RENKLER ---
SIYAH = (0, 0, 0)
BEYAZ = (255, 255, 255)
ASFALT = (50, 50, 50)
CIMEN = (0, 100, 0)
KIRMIZI = (200, 0, 0) # Düşman/Polis
MAVI = (0, 0, 255)    # Polis Çakarı
SARI = (255, 215, 0)  # Şeritler
TOFAS_BEYAZI = (240, 240, 240)
YESIL_KAZANMA = (0, 180, 0)

# --- FONTLAR ---
f_baslik = pygame.font.SysFont("arial black", 30)
f_skor = pygame.font.SysFont("arial", 20, bold=True)
f_buyuk = pygame.font.SysFont("arial black", 40)

# --- DEĞİŞKENLER ---
oyuncu_x = GENISLIK // 2 - 30
oyuncu_y = YUKSEKLIK - 150
oyuncu_hiz = 8
serit_hizi = 10
HEDEF_PUAN = 1000 # Kaçış puanı

# --- ÇİZİM FONKSİYONLARI ---

def araba_ciz(x, y, tip="oyuncu"):
    """Tofaş veya Polis aracı çizer."""
    renk = TOFAS_BEYAZI if tip == "oyuncu" else (20, 20, 20) 
    
    # Gövde
    pygame.draw.rect(ekran, renk, (x, y, 60, 100), border_radius=5)
    
    # Camlar
    pygame.draw.rect(ekran, (50, 50, 100), (x+5, y+20, 50, 15)) 
    pygame.draw.rect(ekran, (50, 50, 100), (x+5, y+65, 50, 10)) 
    
    # Tavan
    pygame.draw.rect(ekran, renk, (x+7, y+35, 46, 30))
    
    # Lastikler
    pygame.draw.rect(ekran, SIYAH, (x-5, y+15, 5, 15)) 
    pygame.draw.rect(ekran, SIYAH, (x+60, y+15, 5, 15)) 
    pygame.draw.rect(ekran, SIYAH, (x-5, y+70, 5, 15)) 
    pygame.draw.rect(ekran, SIYAH, (x+60, y+70, 5, 15)) 
    
    # Polis Çakarları
    if tip == "polis":
        pygame.draw.rect(ekran, KIRMIZI, (x+10, y+40, 20, 5))
        pygame.draw.rect(ekran, MAVI, (x+30, y+40, 20, 5))
    
    # Şüko'nun Egzozu
    if tip == "oyuncu" and random.randint(0, 10) > 8:
        pygame.draw.circle(ekran, (255, 100, 0), (x+15, y+105), random.randint(3, 6))
        pygame.draw.circle(ekran, (255, 100, 0), (x+45, y+105), random.randint(3, 6))

def yol_ciz(serit_kaydirma):
    """Yol ve şeritler."""
    pygame.draw.rect(ekran, CIMEN, (0, 0, 100, YUKSEKLIK))
    pygame.draw.rect(ekran, CIMEN, (GENISLIK-100, 0, 100, YUKSEKLIK))
    pygame.draw.rect(ekran, ASFALT, (100, 0, GENISLIK-200, YUKSEKLIK))
    
    for i in range(-100, YUKSEKLIK, 100):
        pygame.draw.rect(ekran, SARI, (GENISLIK//2 - 5, i + serit_kaydirma, 10, 40))
        pygame.draw.rect(ekran, SARI, (GENISLIK//2 - 120, i + serit_kaydirma, 5, 40)) 
        pygame.draw.rect(ekran, SARI, (GENISLIK//2 + 115, i + serit_kaydirma, 5, 40)) 

def yazi_yaz(yazi, font, renk, x, y, merkez=False):
    img = font.render(yazi, True, renk)
    rect = img.get_rect()
    if merkez: rect.center = (x, y)
    else: rect.topleft = (x, y)
    ekran.blit(img, rect)

# --- OYUN DÖNGÜSÜ ---
def oyun_baslat():
    global oyuncu_x
    
    serit_y = 0
    skor = 0
    hiz_artisi = 0
    
    polisler = [] 
    mermiler = []
    
    durum = "oyun" # oyun, carpisma, kazan
    
    while True:
        # --- 1. Olaylar ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT: sys.exit()
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE: sys.exit()
                
                # Ateş Etme
                if event.key == pygame.K_SPACE and durum == "oyun":
                    mermiler.append([oyuncu_x + 30, oyuncu_y, 0, -15])

        # --- 2. Mantık ve Hareket ---
        if durum == "oyun":
            # KAZANMA KONTROLÜ (YENİ ÖZELLİK)
            if skor >= HEDEF_PUAN:
                durum = "kazan"

            # Yol Akışı
            serit_y += serit_hizi
            if serit_y > 100: serit_y = 0
            
            # Klavye
            keys = pygame.key.get_pressed()
            if keys[pygame.K_a] or keys[pygame.K_LEFT]:
                if oyuncu_x > 105: oyuncu_x -= oyuncu_hiz
            if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
                if oyuncu_x < GENISLIK - 165: oyuncu_x += oyuncu_hiz
            
            # Polis Spawn
            if random.randint(0, 100) < 2 + hiz_artisi:
                serit_secim = random.choice([120, 230, 340, 420]) 
                polisler.append({"x": serit_secim, "y": -150, "hiz": random.randint(5, 9)})
            
            # Polis Hareket ve Çarpışma
            for p in polisler:
                p["y"] += p["hiz"] + (serit_hizi // 2) 
                
                p_rect = pygame.Rect(p["x"], p["y"], 60, 100)
                o_rect = pygame.Rect(oyuncu_x, oyuncu_y, 60, 100)
                
                if o_rect.colliderect(p_rect.inflate(-10, -10)):
                    durum = "carpisma"

            # Skor Artışı
            for p in polisler[:]:
                if p["y"] > YUKSEKLIK:
                    polisler.remove(p)
                    skor += 10
                    if skor % 100 == 0: hiz_artisi += 1 

            # Mermi Vuruş
            for m in mermiler[:]:
                m[1] += m[3] 
                m_rect = pygame.Rect(m[0], m[1], 5, 10)
                vurdu = False
                for p in polisler[:]:
                    p_rect = pygame.Rect(p["x"], p["y"], 60, 100)
                    if m_rect.colliderect(p_rect):
                        polisler.remove(p) 
                        mermiler.remove(m)
                        skor += 50 
                        vurdu = True
                        break
                
                if not vurdu and m[1] < 0:
                    try: mermiler.remove(m)
                    except: pass

        # --- 3. Çizimler ---
        yol_ciz(serit_y)
        araba_ciz(oyuncu_x, oyuncu_y, "oyuncu")
        
        for p in polisler:
            araba_ciz(p["x"], p["y"], "polis")
            
        for m in mermiler:
            pygame.draw.rect(ekran, (255, 200, 0), (m[0], m[1], 4, 10))

        # Üst Panel
        pygame.draw.rect(ekran, SIYAH, (0, 0, GENISLIK, 50))
        yazi_yaz(f"SKOR: {skor} / {HEDEF_PUAN}", f_skor, BEYAZ, 20, 15)
        
        cubuk_uzunluk = (skor / HEDEF_PUAN) * 200
        if cubuk_uzunluk > 200: cubuk_uzunluk = 200
        pygame.draw.rect(ekran, (50, 50, 50), (GENISLIK-220, 15, 200, 20)) # Arkaplan
        pygame.draw.rect(ekran, YESIL_KAZANMA, (GENISLIK-220, 15, cubuk_uzunluk, 20)) # Doluluk

        # --- DURUM EKRANLARI ---
        
        # 1. Kaybetme Ekranı
        if durum == "carpisma":
            perde = pygame.Surface((GENISLIK, YUKSEKLIK)); perde.set_alpha(220); perde.fill(SIYAH)
            ekran.blit(perde, (0,0))
            yazi_yaz("KAZA YAPTIN CANO!", f_baslik, KIRMIZI, GENISLIK/2, YUKSEKLIK/2 - 50, True)
            yazi_yaz(f"Skorun: {skor}", f_skor, BEYAZ, GENISLIK/2, YUKSEKLIK/2 + 10, True)
            yazi_yaz("Tekrar için ENTER'a bas", f_skor, SARI, GENISLIK/2, YUKSEKLIK/2 + 50, True)
            if pygame.key.get_pressed()[pygame.K_RETURN]: oyun_baslat()

        # 2. KAZANMA EKRANI (KOZAN'A VARIŞ)
        elif durum == "kazan":
            perde = pygame.Surface((GENISLIK, YUKSEKLIK)); perde.set_alpha(230); perde.fill(YESIL_KAZANMA)
            ekran.blit(perde, (0,0))
            
            yazi_yaz("HELAL OLSUN KİRVE!", f_buyuk, BEYAZ, GENISLIK/2, YUKSEKLIK/2 - 80, True)
            yazi_yaz("KOZAN TABELASINI GÖRDÜK", f_baslik, SIYAH, GENISLIK/2, YUKSEKLIK/2 - 20, True)
            yazi_yaz("Polisler tozunu yuttu...", f_skor, BEYAZ, GENISLIK/2, YUKSEKLIK/2 + 30, True)
            yazi_yaz(f"Toplam Skor: {skor}", f_baslik, SARI, GENISLIK/2, YUKSEKLIK/2 + 80, True)
            yazi_yaz("Çıkmak için ESC, Tur atmak için ENTER", f_skor, SIYAH, GENISLIK/2, YUKSEKLIK/2 + 130, True)
            
            if pygame.key.get_pressed()[pygame.K_RETURN]: oyun_baslat()

        pygame.display.flip()
        saat.tick(60)

# --- MENÜ ---
def menu():
    while True:
        ekran.fill((30, 30, 40))
        yazi_yaz("ŞÜKO 2", f_baslik, BEYAZ, GENISLIK/2, 100, True)
        yazi_yaz("KOZAN FİRARI", f_baslik, KIRMIZI, GENISLIK/2, 150, True)
        yazi_yaz(f"HEDEF: {HEDEF_PUAN} PUAN", f_skor, SARI, GENISLIK/2, 200, True)
        
        araba_ciz(GENISLIK/2 - 30, 300, "oyuncu")
        
        btn = pygame.Rect(GENISLIK/2 - 100, 500, 200, 60)
        pygame.draw.rect(ekran, SARI, btn)
        yazi_yaz("GAZLA", f_baslik, SIYAH, GENISLIK/2, 530, True)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT: sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if btn.collidepoint(event.pos):
                    oyun_baslat()

        pygame.display.flip()
        saat.tick(60)

if __name__ == "__main__":
    menu()