import pygame
import sys
import time

# --- PYGAME BAŞLATMA ---
pygame.init()
pygame.mixer.init() 

# Ekran Boyutları
GENISLIK, YUKSEKLIK = 800, 600
ekran = pygame.display.set_mode((GENISLIK, YUKSEKLIK))
pygame.display.set_caption("Şüko ve Pis İşleri 1 - Para Babası Edition")

# Renkler
BEYAZ = (255, 255, 255)
SIYAH = (0, 0, 0)
KIRMIZI = (200, 0, 0)
YESIL = (0, 200, 0)
MAVI = (0, 0, 200)
ALTIN = (218, 165, 32)
GRİ_DUVAR = (100, 100, 100)
GRİ_ZEMİN = (50, 50, 50)
HALI_RENGI = (150, 0, 0)

saat = pygame.time.Clock()

# --- SESLERİ YÜKLE ---
sesler = {}
try:
    # Dosyalar klasörde varsa yükler
    sesler["berk"] = pygame.mixer.Sound("berk_korku.mp3")
    sesler["ayse"] = pygame.mixer.Sound("ayse_masal.mp3")
    sesler["mehmet"] = pygame.mixer.Sound("mehmet_su.mp3")
    sesler["dogru"] = pygame.mixer.Sound("uyudu_ok.mp3")
    sesler["yanlis"] = pygame.mixer.Sound("yakalandik.mp3")
    sesler["kazan"] = pygame.mixer.Sound("kazandin.mp3")
except:
    print("UYARI: Ses dosyaları bulunamadı! Oyun sessiz çalışacak.")

def ses_cal(isim):
    if isim in sesler:
        pygame.mixer.stop()
        sesler[isim].play()

# --- FONTLAR ---
font_baslik = pygame.font.SysFont("arial black", 40)
font_normal = pygame.font.SysFont("arial", 20, bold=True)
font_diyalog = pygame.font.SysFont("arial", 24)

# --- ÇİZİM FONKSİYONLARI ---
def sahne_ciz(durum):
    """Resim dosyası yoksa burası odayı çizer"""
    # 1. Duvarlar
    pygame.draw.rect(ekran, GRİ_DUVAR, (0, 0, GENISLIK, 150)) # Arka Duvar
    pygame.draw.rect(ekran, GRİ_ZEMİN, (0, 150, GENISLIK, YUKSEKLIK - 150)) # Zemin
    
    # 2. Halı
    pygame.draw.rect(ekran, HALI_RENGI, (200, 250, 400, 250)) 
    
    # 3. Detaylar (Süpürgelik)
    pygame.draw.line(ekran, SIYAH, (0, 150), (GENISLIK, 150), 5)

def yazi_yaz(yazi, font, renk, x, y, merkez=False):
    img = font.render(yazi, True, renk)
    rect = img.get_rect()
    if merkez:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)
    ekran.blit(img, rect)

# --- OYUN DÖNGÜSÜ ---
def oyun_baslat():
    # Karakterler
    suko = pygame.Rect(100, 400, 40, 60)
    hiz = 5

    torunlar = [
        {"rect": pygame.Rect(650, 200, 40, 60), "ad": "Berk", "uyudu": False, "soru": "Dışarıdan silah sesi geliyor!", "cvp": ["A) Susturucu yok onlarda.", "B) Egzoz o yavrum uyu."], "d_cvp": 1, "ses": "berk"},
        {"rect": pygame.Rect(650, 350, 40, 60), "ad": "Ayşe", "uyudu": False, "soru": "Masal anlatır mısın?", "cvp": ["A) Bir varmış bir yokmuş.", "B) Bir gün sıkıyoruz..."], "d_cvp": 0, "ses": "ayse"},
        {"rect": pygame.Rect(650, 500, 40, 60), "ad": "Mehmet", "uyudu": False, "soru": "Su verir misin?", "cvp": ["A) Al bakalım.", "B) Zıkkım iç!"], "d_cvp": 0, "ses": "mehmet"}
    ]

    durum = "geziyor" # geziyor, sohbet, bitti, kazan
    aktif_torun = -1
    calindi_kazan = False

    while True:
        # 1. Olaylar
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE: return # Ana menüye dön

                if durum == "sohbet":
                    secim = -1
                    if event.key == pygame.K_a: secim = 0
                    if event.key == pygame.K_b: secim = 1
                    
                    if secim != -1:
                        torun = torunlar[aktif_torun]
                        if secim == torun["d_cvp"]:
                            torun["uyudu"] = True
                            durum = "geziyor"
                            ses_cal("dogru")
                        else:
                            durum = "bitti"
                            ses_cal("yanlis")

                elif durum == "geziyor":
                    if event.key == pygame.K_e:
                        for i, t in enumerate(torunlar):
                            # Torunun yakınına gelince
                            if suko.colliderect(t["rect"].inflate(40,40)) and not t["uyudu"]:
                                durum = "sohbet"
                                aktif_torun = i
                                ses_cal(t["ses"])

        # 2. Hareket
        keys = pygame.key.get_pressed()
        if durum == "geziyor":
            if keys[pygame.K_w] and suko.y > 150: suko.y -= hiz
            if keys[pygame.K_s] and suko.y < YUKSEKLIK-60: suko.y += hiz
            if keys[pygame.K_a] and suko.x > 0: suko.x -= hiz
            if keys[pygame.K_d] and suko.x < GENISLIK-40: suko.x += hiz

            if all(t["uyudu"] for t in torunlar):
                durum = "kazan"
                if not calindi_kazan:
                    ses_cal("kazan"); calindi_kazan = True

        # 3. Çizimler
        sahne_ciz(durum) # Odayı çiz

        # Torunları Çiz
        for t in torunlar:
            renk = YESIL if t["uyudu"] else KIRMIZI
            pygame.draw.rect(ekran, renk, t["rect"])
            yazi_yaz(t["ad"], font_normal, BEYAZ, t["rect"].x-10, t["rect"].y-25)
            if t["uyudu"]: yazi_yaz("Zzz", font_normal, BEYAZ, t["rect"].x, t["rect"].y+10)

        # Şüko Çiz
        pygame.draw.rect(ekran, MAVI, suko)
        yazi_yaz("Şüko", font_normal, BEYAZ, suko.x-10, suko.y-25)

        # Bilgi Paneli
        pygame.draw.rect(ekran, SIYAH, (0, 0, 220, 90))
        yazi_yaz("Yön Tuşları: Gez", font_normal, BEYAZ, 10, 10)
        yazi_yaz("E Tuşu: Konuş", font_normal, BEYAZ, 10, 35)
        yazi_yaz("ESC: Menü", font_normal, BEYAZ, 10, 60)

        # Durum Ekranları
        if durum == "sohbet":
            t = torunlar[aktif_torun]
            pygame.draw.rect(ekran, SIYAH, (50, 400, 700, 180))
            pygame.draw.rect(ekran, BEYAZ, (50, 400, 700, 180), 3)
            yazi_yaz(t["ad"] + ": " + t["soru"], font_diyalog, ALTIN, 70, 420)
            yazi_yaz(t["cvp"][0], font_diyalog, BEYAZ, 70, 470)
            yazi_yaz(t["cvp"][1], font_diyalog, BEYAZ, 70, 510)
            yazi_yaz("[A] veya [B] tuşuna bas", font_normal, (150,150,150), 70, 550)

        if durum == "bitti":
            ekran.fill(SIYAH)
            yazi_yaz("YAKALANDIN!", font_baslik, KIRMIZI, GENISLIK/2, YUKSEKLIK/2, True)
            yazi_yaz("ESC bas çık", font_normal, BEYAZ, GENISLIK/2, YUKSEKLIK/2 + 50, True)

        if durum == "kazan":
            yazi_yaz("GÖREV TAMAM!", font_baslik, ALTIN, GENISLIK/2, YUKSEKLIK/2, True)
            yazi_yaz("Şüko rahatladı...", font_normal, BEYAZ, GENISLIK/2, YUKSEKLIK/2 + 50, True)

        pygame.display.flip()
        saat.tick(60)

# --- GİRİŞ MENÜSÜ ---
def menu():
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT: pygame.quit(); sys.exit()
            
            # Tıklama Kontrolü
            if event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = pygame.mouse.get_pos()
                # Başla butonu alanı
                if GENISLIK/2 - 100 < mx < GENISLIK/2 + 100 and 250 < my < 310:
                    oyun_baslat()
                # Çıkış butonu alanı
                if GENISLIK/2 - 100 < mx < GENISLIK/2 + 100 and 350 < my < 410:
                    pygame.quit(); sys.exit()

        ekran.fill(SIYAH) # Giriş arka planı
        yazi_yaz("ŞÜKO VE PİS İŞLERİ", font_baslik, ALTIN, GENISLIK/2, 100, True)
        
        # Butonlar
        pygame.draw.rect(ekran, KIRMIZI, (GENISLIK/2 - 100, 250, 200, 60))
        yazi_yaz("BAŞLA", font_normal, BEYAZ, GENISLIK/2, 280, True)
        
        pygame.draw.rect(ekran, GRİ_DUVAR, (GENISLIK/2 - 100, 350, 200, 60))
        yazi_yaz("ÇIKIŞ", font_normal, BEYAZ, GENISLIK/2, 380, True)

        pygame.display.flip()
        saat.tick(60)

if __name__ == "__main__":
    menu()