import pygame
import sys

# --- BAŞLANGIÇ AYARLARI ---
pygame.init()
GENISLIK, YUKSEKLIK = 1000, 700
ekran = pygame.display.set_mode((GENISLIK, YUKSEKLIK))
pygame.display.set_caption("ŞÜKO 3: İTALYA SÜRGÜNÜ (THE GODFATHER)")
saat = pygame.time.Clock()

# --- RENKLER ---
SIYAH = (0, 0, 0)
BEYAZ = (255, 255, 255)
KIRMIZI = (200, 0, 0)
YESIL = (0, 180, 0)
ALTIN = (255, 215, 0)
MAVI_EKRAN = (20, 20, 40) # Telefon ekranı rengi
BUTON_RENK = (50, 50, 50)
BUTON_HOVER = (80, 80, 80)

# --- FONTLAR ---
f_isim = pygame.font.SysFont("arial black", 24)
f_diyalog = pygame.font.SysFont("arial", 20)
f_secenek = pygame.font.SysFont("arial", 18, bold=True)
f_sonuc = pygame.font.SysFont("arial black", 36)

# --- RESİM YÜKLEME FONKSİYONU ---
def resim_yukle(isim, g, y):
    try:
        img = pygame.image.load(isim)
        img = pygame.transform.scale(img, (g, y))
        return img, True
    except FileNotFoundError:
        return None, False

# --- HİKAYE VERİLERİ ---
konusmalar = [
    {
        "kim": "Torun Berkcan",
        "durum": "ariyor", # Telefon çalıyor
        "metin": "BERKCAN ARIYOR...\n(Görüntülü Arama)",
        "secenekler": [
            {"txt": "Telefonu Aç", "puan": 0, "sonraki": 1},
            {"txt": "Meşgule At (Ayıp Olur)", "puan": -50, "sonraki": 99} # 99 = Kötü son
        ]
    },
    {
        "kim": "Torun Berkcan",
        "durum": "konusuyor",
        "metin": "Dede! Haberlerde seni gördük! İtalya'da ne işin var?\nPolisler senin mafya babası olduğunu söylüyor! Doğru mu?",
        "secenekler": [
            {"txt": "Yalan yavrum, montaj onlar. Yapay zeka yapmış.", "puan": -10, "sonraki": 2},
            {"txt": "Doğru aslanım. Deden Adana'nın Sefiri oldu.", "puan": +20, "sonraki": 3}
        ]
    },
    { # Yalan söylersen (ID: 2)
        "kim": "Torun Berkcan",
        "durum": "konusuyor",
        "metin": "Dede bizi kandırma! Altında Ferrari var, arkanda Kolezyum!\nBabaannem her şeyi anlattı. Bize haram para mı yedirdin?",
        "secenekler": [
            {"txt": "Sus bakim! O paralarla sana PlayStation aldık!", "puan": -20, "sonraki": 4},
            {"txt": "Tamam affet. Sizin geleceğiniz için mecburdum.", "puan": +10, "sonraki": 4}
        ]
    },
    { # Doğruyu söylersen (ID: 3)
        "kim": "Torun Berkcan",
        "durum": "konusuyor",
        "metin": "Vay be... Dede harbi Godfather olmuşsun.\nPeki bizim okul parasını ödeyecek misin hala?",
        "secenekler": [
            {"txt": "Ayıpsın! İtalya'yı üzerinize yaparım!", "puan": +30, "sonraki": 4},
            {"txt": "Yok, artık paraları İtalyan manitalarla yicem.", "puan": -50, "sonraki": 99}
        ]
    },
    { # Final öncesi (ID: 4)
        "kim": "Torun Berkcan",
        "durum": "konusuyor",
        "metin": "Dede, polisler evimizi bastı. Bize 'Dedeniz nerede' diye soruyorlar.\nNe diyelim?",
        "secenekler": [
            {"txt": "Satmayın beni! Bilmiyoruz deyin.", "puan": +10, "sonraki": 100}, # 100 = Final Kontrol
            {"txt": "Adresi verin, buraya da gelsinler çatışalım!", "puan": -10, "sonraki": 100}
        ]
    }
]

# --- OYUN SINIFI ---
def oyun_baslat():
    # Değişkenler
    sahne_no = 0
    sevgi_puani = 50 # 0 ile 100 arası
    oyun_aktif = True
    sonuc_ekrani = False
    sonuc_mesaji = ""

    # Görselleri Yükle
    bg_img, bg_var = resim_yukle("italya_bg.jpg", GENISLIK, YUKSEKLIK)
    tel_img, tel_var = resim_yukle("telefon.png", 400, 700)
    torun_img, torun_var = resim_yukle("torun.jpg", 320, 300)

    while oyun_aktif:
        # --- 1. Olaylar ---
        fare_x, fare_y = pygame.mouse.get_pos()
        tiklama = False
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT: sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                tiklama = True

        # --- 2. Çizimler ---
        
        # ARKA PLAN (İTALYA)
        if bg_var:
            ekran.blit(bg_img, (0, 0))
        else:
            # Resim yoksa İtalya bayrağı renkleri
            pygame.draw.rect(ekran, (0, 140, 69), (0, 0, GENISLIK//3, YUKSEKLIK)) # Yeşil
            pygame.draw.rect(ekran, (240, 240, 240), (GENISLIK//3, 0, GENISLIK//3, YUKSEKLIK)) # Beyaz
            pygame.draw.rect(ekran, (205, 33, 42), (2*GENISLIK//3, 0, GENISLIK//3, YUKSEKLIK)) # Kırmızı
            yazi_yaz("İTALYA / ROMA", f_sonuc, SIYAH, 50, 50)

        # Şüko (Sol altta kahve içiyor gibi duralım)
        pygame.draw.circle(ekran, (50, 50, 50), (150, YUKSEKLIK), 120) # Şüko Kafa
        yazi_yaz("ŞÜKO", f_isim, BEYAZ, 110, YUKSEKLIK-50)

        # TELEFON EKRANI (Ortada)
        tel_x = GENISLIK // 2 - 200
        tel_y = 0
        
        # Telefon Çerçevesi
        if tel_var:
            ekran.blit(tel_img, (tel_x, tel_y))
            ekran_ic_x = tel_x + 25
            ekran_ic_y = tel_y + 80
            ekran_ic_w = 350
            ekran_ic_h = 550
        else:
            # Resim yoksa dikdörtgen çiz
            pygame.draw.rect(ekran, (10, 10, 10), (tel_x, 20, 400, 660), border_radius=30)
            ekran_ic_x = tel_x + 20
            ekran_ic_y = 60
            ekran_ic_w = 360
            ekran_ic_h = 580

        # Telefon İç Ekranı (Karanlık Mod)
        pygame.draw.rect(ekran, MAVI_EKRAN, (ekran_ic_x, ekran_ic_y, ekran_ic_w, ekran_ic_h))

        if not sonuc_ekrani:
            sahne = konusmalar[sahne_no]

            # Arayan Kişinin Resmi (Torun)
            resim_alani = pygame.Rect(ekran_ic_x + 20, ekran_ic_y + 50, 320, 250)
            if torun_var:
                ekran.blit(torun_img, (resim_alani.x, resim_alani.y))
            else:
                pygame.draw.rect(ekran, (100, 100, 100), resim_alani) # Resim yoksa gri kutu
                yazi_yaz("TORUN RESMİ", f_secenek, BEYAZ, resim_alani.x+100, resim_alani.y+100)
            
            # Arayan İsmi
            yazi_yaz(sahne["kim"], f_isim, BEYAZ, ekran_ic_x + 20, ekran_ic_y + 10)

            # Torunun Konuşması
            satirlar = sahne["metin"].split('\n')
            for i, satir in enumerate(satirlar):
                yazi_yaz(satir, f_diyalog, ALTIN, ekran_ic_x + 10, ekran_ic_y + 320 + (i*25))

            # SEÇENEKLER (Butonlar)
            btn_y = ekran_ic_y + 420
            for i, secenek in enumerate(sahne["secenekler"]):
                btn_rect = pygame.Rect(ekran_ic_x + 10, btn_y + (i * 70), ekran_ic_w - 20, 60)
                
                # Mouse üzerine gelince renk değişsin
                renk = BUTON_HOVER if btn_rect.collidepoint((fare_x, fare_y)) else BUTON_RENK
                pygame.draw.rect(ekran, renk, btn_rect, border_radius=10)
                pygame.draw.rect(ekran, BEYAZ, btn_rect, 2, border_radius=10) # Çerçeve
                
                # Yazıyı ortala
                yazi_yaz(secenek["txt"], f_secenek, BEYAZ, btn_rect.x + 10, btn_rect.y + 20)

                # Tıklama Kontrolü
                if tiklama and btn_rect.collidepoint((fare_x, fare_y)):
                    sevgi_puani += secenek["puan"]
                    
                    if secenek["sonraki"] == 99: # Kötü Son
                        sonuc_mesaji = "TORUNLAR SENİ REDDETTİ!\n'Artık bizim dedemiz yok' dediler."
                        sonuc_ekrani = True
                    elif secenek["sonraki"] == 100: # Final Kontrolü
                        if sevgi_puani >= 50:
                            sonuc_mesaji = "AİLE BAĞLARI KUVVETLENDİ!\nTorunlar seni İtalya'da ziyarete geliyor."
                        else:
                            sonuc_mesaji = "ARANIZ BOZULDU.\nTorunlar sadece para gönderirsen konuşuyor."
                        sonuc_ekrani = True
                    else:
                        sahne_no = secenek["sonraki"] # Sonraki sahneye geç

        else:
            # --- SONUÇ EKRANI ---
            pygame.draw.rect(ekran, SIYAH, (ekran_ic_x, ekran_ic_y + 150, ekran_ic_w, 300))
            
            renk = YESIL if sevgi_puani >= 50 else KIRMIZI
            yazi_yaz("OYUN BİTTİ", f_sonuc, renk, ekran_ic_x + 80, ekran_ic_y + 180)
            
            satirlar = sonuc_mesaji.split('\n')
            for i, satir in enumerate(satirlar):
                yazi_yaz(satir, f_secenek, BEYAZ, ekran_ic_x + 20, ekran_ic_y + 250 + (i*30))
            
            yazi_yaz(f"Sevgi Puanı: {sevgi_puani}", f_diyalog, ALTIN, ekran_ic_x + 100, ekran_ic_y + 350)

        # Sevgi Metresi (Ekranın sağında)
        pygame.draw.rect(ekran, SIYAH, (GENISLIK - 60, 100, 30, 400)) # Arkaplan
        doluluk = (sevgi_puani / 100) * 400
        if doluluk < 0: doluluk = 0
        if doluluk > 400: doluluk = 400
        renk_bar = KIRMIZI if sevgi_puani < 40 else YESIL
        pygame.draw.rect(ekran, renk_bar, (GENISLIK - 60, 500 - doluluk, 30, doluluk))
        yazi_yaz("SEVGİ", f_secenek, BEYAZ, GENISLIK - 70, 510)

        pygame.display.flip()
        saat.tick(60)

def yazi_yaz(yazi, font, renk, x, y):
    img = font.render(yazi, True, renk)
    ekran.blit(img, (x, y))

if __name__ == "__main__":
    oyun_baslat()