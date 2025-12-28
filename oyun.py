import pygame
import sys
import time
import random

# --- PYGAME BAŞLATMA ---
pygame.init()
pygame.mixer.init() 

# Ekran Boyutları
GENISLIK, YUKSEKLIK = 800, 600
ekran = pygame.display.set_mode((GENISLIK, YUKSEKLIK))
pygame.display.set_caption("Şüko ve Pis İşleri: Sezon 2")

# Renkler
BEYAZ = (255, 255, 255)
SIYAH = (0, 0, 0)
KIRMIZI = (200, 0, 0)
YESIL = (0, 200, 0)
MAVI = (0, 0, 200)
ALTIN = (218, 165, 32)

saat = pygame.time.Clock()

# --- FONTLAR ---
font_baslik = pygame.font.SysFont("arial black", 40)
font_normal = pygame.font.SysFont("arial", 20, bold=True)
font_diyalog = pygame.font.SysFont("arial", 22)

# --- YENİ ÖZELLİK: AKILLI RESİM YÜKLEYİCİ ---
def resim_yukle(dosya_adi, genislik, yukseklik, yedek_renk):
    """Resim varsa yükler, yoksa renkli kutu yaratır (Oyun çökmez)"""
    try:
        resim = pygame.image.load(dosya_adi).convert_alpha() # Şeffaflık için convert_alpha
        resim = pygame.transform.scale(resim, (genislik, yukseklik))
        return resim, True # Resim var
    except FileNotFoundError:
        # Resim yoksa, o boyutta boş bir yüzey yarat ve boya
        resim = pygame.Surface((genislik, yukseklik))
        resim.fill(yedek_renk)
        return resim, False # Resim yok, renk kullanıldı

# --- YARDIMCI: YAZI YAZMA ---
def yazi_yaz(yazi, font, renk, x, y, merkez=False):
    img = font.render(yazi, True, renk)
    rect = img.get_rect()
    if merkez: rect.center = (x, y)
    else: rect.topleft = (x, y)
    ekran.blit(img, rect)

# ==========================================
# BÖLÜM 1: TORUNLARI UYUTMA (ESKİ BÖLÜM)
# ==========================================
def bolum_1():
    suko = pygame.Rect(100, 400, 40, 60)
    hiz = 5
    
    # Bölüm 1'de Şüko henüz ev kıyafetinde (Mavi Kutu)
    suko_gorsel, resim_var_mi = resim_yukle("suko_pijama.png", 40, 60, MAVI)

    torunlar = [
        {"rect": pygame.Rect(650, 200, 40, 60), "ad": "Berk", "uyudu": False, "soru": "Dışarıdan silah sesi geliyor!", "cvp": ["A) Susturucu yok.", "B) Egzoz o uyu."], "d_cvp": 1},
        {"rect": pygame.Rect(650, 350, 40, 60), "ad": "Ayşe", "uyudu": False, "soru": "Masal anlat?", "cvp": ["A) Bir varmış...", "B) Hasımları taradık..."], "d_cvp": 0},
        {"rect": pygame.Rect(650, 500, 40, 60), "ad": "Mehmet", "uyudu": False, "soru": "Su ver?", "cvp": ["A) Al bakalım.", "B) Zıkkım iç!"], "d_cvp": 0}
    ]

    durum = "geziyor"
    aktif_torun = -1

    while True:
        ekran.fill((50, 50, 60)) # Ev duvar rengi

        for event in pygame.event.get():
            if event.type == pygame.QUIT: pygame.quit(); sys.exit()
            
            if durum == "sohbet" and event.type == pygame.KEYDOWN:
                secim = -1
                if event.key == pygame.K_a: secim = 0
                elif event.key == pygame.K_b: secim = 1
                
                if secim != -1:
                    if secim == torunlar[aktif_torun]["d_cvp"]:
                        torunlar[aktif_torun]["uyudu"] = True
                        durum = "geziyor"
                    else:
                        durum = "bitti"

            elif durum == "geziyor" and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_e:
                    for i, t in enumerate(torunlar):
                        if suko.colliderect(t["rect"].inflate(40,40)) and not t["uyudu"]:
                            durum = "sohbet"; aktif_torun = i

        # Hareket
        keys = pygame.key.get_pressed()
        if durum == "geziyor":
            if keys[pygame.K_w] and suko.y > 0: suko.y -= hiz
            if keys[pygame.K_s] and suko.y < YUKSEKLIK-60: suko.y += hiz
            if keys[pygame.K_a] and suko.x > 0: suko.x -= hiz
            if keys[pygame.K_d] and suko.x < GENISLIK-40: suko.x += hiz

            if all(t["uyudu"] for t in torunlar):
                durum = "kazan"

        # Çizimler
        for t in torunlar:
            renk = YESIL if t["uyudu"] else KIRMIZI
            pygame.draw.rect(ekran, renk, t["rect"]) # Torunlar hala kutu (Önemli değil)
            yazi_yaz(t["ad"], font_normal, BEYAZ, t["rect"].x-10, t["rect"].y-25)

        # Şüko Çizimi (Görseli basıyoruz)
        ekran.blit(suko_gorsel, suko)

        if durum == "sohbet":
            t = torunlar[aktif_torun]
            pygame.draw.rect(ekran, SIYAH, (50, 400, 700, 150))
            pygame.draw.rect(ekran, BEYAZ, (50, 400, 700, 150), 3)
            yazi_yaz(t["soru"], font_diyalog, ALTIN, 70, 420)
            yazi_yaz(t["cvp"][0], font_diyalog, BEYAZ, 70, 460)
            yazi_yaz(t["cvp"][1], font_diyalog, BEYAZ, 70, 500)

        elif durum == "kazan":
            pygame.draw.rect(ekran, SIYAH, (200, 200, 400, 200))
            pygame.draw.rect(ekran, YESIL, (200, 200, 400, 200), 3)
            yazi_yaz("BÖLÜM 1 BİTTİ!", font_baslik, YESIL, GENISLIK/2, 250, True)
            yazi_yaz("2. Bölüm için ENTER'a bas", font_normal, BEYAZ, GENISLIK/2, 320, True)
            
            keys = pygame.key.get_pressed()
            if keys[pygame.K_RETURN]: # Enter tuşu
                bolum_2() # 2. Bölüme zıpla

        elif durum == "bitti":
            ekran.fill(SIYAH)
            yazi_yaz("YAKALANDIN!", font_baslik, KIRMIZI, GENISLIK/2, YUKSEKLIK/2, True)
            yazi_yaz("Yeniden başlamak için programı kapat aç.", font_normal, BEYAZ, GENISLIK/2, YUKSEKLIK/2+50, True)

        pygame.display.flip()
        saat.tick(60)

# ==========================================
# BÖLÜM 2: ADANA SOKAKLARI (YENİ 2D BÖLÜM)
# ==========================================
def bolum_2():
    # --- 2. Bölüm Hazırlıkları ---
    
    # 1. Şüko artık takım elbiseli (Resim yükle)
    # Eğer 'suko.png' yoksa MAVİ kutu olur.
    suko_img, _ = resim_yukle("suko.png", 60, 90, MAVI) 
    suko_rect = pygame.Rect(50, 300, 60, 90)
    
    # 2. Hasımlar (Borçlular)
    # Eğer 'hasim.png' yoksa KIRMIZI kutu olur.
    hasim_img, _ = resim_yukle("hasim.png", 60, 90, KIRMIZI)
    
    # Düşmanları rastgele yerleştir
    dusmanlar = []
    for i in range(5):
        d_rect = pygame.Rect(random.randint(300, 700), random.randint(50, 500), 60, 90)
        dusmanlar.append({"rect": d_rect, "aktif": True})

    toplanan_para = 0
    hedef_para = 500 # 5 kişi * 100 lira

    # Bölüm Döngüsü
    while True:
        # Zemin Rengi (Asfalt Grisi)
        ekran.fill((40, 40, 40))
        
        # Yol Şeritleri (Süs olsun)
        pygame.draw.rect(ekran, BEYAZ, (0, 290, GENISLIK, 20)) 

        for event in pygame.event.get():
            if event.type == pygame.QUIT: pygame.quit(); sys.exit()

        # Hareket (Şüko)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w] and suko_rect.y > 0: suko_rect.y -= 5
        if keys[pygame.K_s] and suko_rect.y < YUKSEKLIK-90: suko_rect.y += 5
        if keys[pygame.K_a] and suko_rect.x > 0: suko_rect.x -= 5
        if keys[pygame.K_d] and suko_rect.x < GENISLIK-60: suko_rect.x += 5

        # Çarpışma ve Para Toplama
        for dusman in dusmanlar:
            if dusman["aktif"]:
                # Düşmanı Çiz (Resimle)
                ekran.blit(hasim_img, dusman["rect"])
                
                # Eğer Şüko çarparsa
                if suko_rect.colliderect(dusman["rect"]):
                    dusman["aktif"] = False
                    toplanan_para += 100
                    # Efekt sesi buraya eklenebilir
        
        # Şüko'yu Çiz (Resimle)
        ekran.blit(suko_img, suko_rect)

        # Arayüz (UI)
        yazi_yaz(f"BÖLÜM 2 - Hasılat: {toplanan_para} TL", font_baslik, ALTIN, 20, 20)
        
        if toplanan_para == hedef_para:
            yazi_yaz("TÜM PARALAR TOPLANDI!", font_baslik, YESIL, GENISLIK/2, YUKSEKLIK/2, True)
            yazi_yaz("Şüko Krallığını İlan Etti. (SON)", font_normal, BEYAZ, GENISLIK/2, YUKSEKLIK/2 + 50, True)

        pygame.display.flip()
        saat.tick(60)

# --- MENÜ ---
def menu():
    while True:
        ekran.fill(SIYAH)
        yazi_yaz("ŞÜKO: MAFYA YOLUNDA", font_baslik, ALTIN, GENISLIK/2, 100, True)
        
        # Başla Butonu
        btn_rect = pygame.Rect(GENISLIK/2 - 100, 250, 200, 60)
        pygame.draw.rect(ekran, KIRMIZI, btn_rect)
        yazi_yaz("BAŞLA", font_normal, BEYAZ, GENISLIK/2, 280, True)

        for event in pygame.event.get():
            if event.type == pygame.QUIT: pygame.quit(); sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if btn_rect.collidepoint(event.pos):
                    bolum_1() # Oyunu Başlat

        pygame.display.flip()
        saat.tick(60)

if __name__ == "__main__":
    menu()