from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
import random

app = Ursina()

# --- AYARLAR VE ATMOSFER ---
window.color = color.black
scene.fog_color = color.light_gray
scene.fog_density = 0.02
Sky(color=color.light_gray)

# --- ZEMİN ---
zemin = Entity(model='plane', texture='grass', scale=(500, 1, 500), texture_scale=(50, 50), collider='box')

# --- OYUNCU ---
oyuncu = FirstPersonController()
oyuncu.speed = 0 # Başlangıç hızı 0 (Artık gaza basınca hızlanacak)
oyuncu.cursor.visible = False
oyuncu.gravity = 0.5
maksimum_hiz = 50

# Motor Gidonu
gidon = Entity(parent=camera.ui, model='cube', color=color.black, scale=(0.6, 0.1, 0.3), position=(0, -0.4, 0.5))

# --- BİNALAR VE HARİTA SİSTEMİ ---
binalar = []
harita_noktalari = [] # Mini haritadaki noktalar
bina_sayisi = 80

# 1. MİNİ HARİTA (SOL ALT)
harita_arkaplan = Entity(
    parent=camera.ui,
    model='quad',
    color=color.rgba(0, 0, 0, 150), # Yarı saydam siyah
    position=window.bottom_left + Vec2(0.15, 0.15), # Sol alttan biraz yukarı ve sağa
    scale=(0.25, 0.25)
)

# Haritanın ortasındaki biz (Oyuncu oku)
harita_oyuncu = Entity(parent=harita_arkaplan, model='circle', color=color.yellow, scale=0.05)

# Binaları oluştur
for i in range(bina_sayisi):
    # 3D Dünyadaki Bina
    bina = Entity(
        model='cube', color=color.gray, texture='brick',
        scale=(random.randint(5, 15), random.randint(10, 50), random.randint(5, 15)),
        position=(random.choice([-1, 1]) * random.randint(20, 100), 0, random.randint(10, 400)),
        collider='box'
    )
    bina.y = bina.scale_y / 2
    binalar.append(bina)

    # Mini Haritadaki Karşılığı (Nokta)
    nokta = Entity(parent=harita_arkaplan, model='quad', color=color.white, scale=0.03)
    harita_noktalari.append(nokta)

# --- GÖSTERGELER (SAĞ ALT) ---
panel_arkaplan = Entity(
    parent=camera.ui,
    model='quad',
    color=color.rgba(0, 0, 0, 150),
    position=window.bottom_right + Vec2(-0.25, 0.15),
    scale=(0.45, 0.25)
)

# Değişkenler
benzin = 100
hararet = 0
anlik_hiz = 0

# Yazılar ve Çubuklar
# HIZ
Text(text='HIZ', parent=panel_arkaplan, position=(-0.45, 0.35), scale=2)
hiz_yazisi = Text(text='0 km/h', parent=panel_arkaplan, position=(-0.45, 0.20), scale=2, color=color.cyan)

# BENZİN (Yeşil Çubuk)
Text(text='BENZIN', parent=panel_arkaplan, position=(-0.45, 0.05), scale=1.5)
benzin_cubugu_arkaplan = Entity(parent=panel_arkaplan, model='quad', color=color.dark_gray, scale=(0.9, 0.05), position=(0, -0.05))
benzin_cubugu = Entity(parent=panel_arkaplan, model='quad', color=color.green, scale=(0.9, 0.05), position=(0, -0.05))

# HARARET (Kırmızı Çubuk)
Text(text='HARARET', parent=panel_arkaplan, position=(-0.45, -0.20), scale=1.5)
hararet_cubugu_arkaplan = Entity(parent=panel_arkaplan, model='quad', color=color.dark_gray, scale=(0.9, 0.05), position=(0, -0.30))
hararet_cubugu = Entity(parent=panel_arkaplan, model='quad', color=color.red, scale=(0, 0.05), position=(-0.45, -0.30)) # Soldan başlayıp sağa dolacak
# Hararet çubuğunun merkezini sola alıyoruz ki büyürken sağa doğru büyüsün
hararet_cubugu.origin_x = -0.5 

# --- OYUN DÖNGÜSÜ ---
def update():
    global benzin, hararet, anlik_hiz

    # 1. HAREKET VE FİZİK MANTIĞI
    if held_keys['w'] and benzin > 0:
        # Hızlanma
        if anlik_hiz < maksimum_hiz:
            anlik_hiz += 0.5
        
        # Benzin Tüketimi
        benzin -= 0.02
        
        # Hararet Artışı (Hızlandıkça motor ısınır)
        if hararet < 100:
            hararet += 0.05
            
        # Gidon titremesi
        gidon.x = random.uniform(-0.005, 0.005)
    else:
        # Yavaşlama (Sürtünme)
        if anlik_hiz > 0:
            anlik_hiz -= 0.2
        
        # Hararet Soğuması
        if hararet > 0:
            hararet -= 0.1

    # Hız değerini oyuncuya uygula
    oyuncu.speed = anlik_hiz
    if anlik_hiz < 0: anlik_hiz = 0 # Eksiye düşmesin

    # 2. GÖSTERGELERİ GÜNCELLE
    hiz_yazisi.text = str(int(anlik_hiz * 3)) + " km/h" # Oyundaki hızı km/h gibi göster
    
    # Benzin Çubuğu (Yüzdeye göre küçült)
    benzin_cubugu.scale_x = 0.9 * (benzin / 100)
    
    # Hararet Çubuğu (Yüzdeye göre büyüt)
    hararet_cubugu.scale_x = 0.9 * (hararet / 100)
    
    # Uyarı Renkleri
    if benzin < 20: benzin_cubugu.color = color.red # Benzin azsa kırmızı yap
    if hararet > 80: hararet_cubugu.color = color.yellow # Hararet çoksa sarı yap

    # 3. SONSUZ DÜNYA VE MİNİ HARİTA GÜNCELLEMESİ
    zemin.x = oyuncu.x
    zemin.z = oyuncu.z
def update():
    global benzin, hararet, anlik_hiz

    # ... (Hızlanma ve Benzin kodları aynı kalacak) ...

    # --- YENİ GİDON ANİMASYONU ---
    # Sağa sola dönerken gidon resmini hafifçe yatır (Tilt efekti)
    if held_keys['a']:
        gidon.rotation_z = 5   # Sola yatış
        gidon.x = 0.05         # Hafif sağa kayış (ters perspektif)
    elif held_keys['d']:
        gidon.rotation_z = -5  # Sağa yatış
        gidon.x = -0.05        # Hafif sola kayış
    else:
        # Tuş bırakılınca yavaşça merkeze dön (Lerp - Yumuşak geçiş)
        gidon.rotation_z = lerp(gidon.rotation_z, 0, 0.1)
        gidon.x = lerp(gidon.x, 0, 0.1)

    # Motor çalışıyorsa ve hız varsa titret
    if anlik_hiz > 0:
        gidon.y = -0.3 + random.uniform(-0.002, 0.002) # Titreme şiddeti
    
    # ... (Geri kalan kodlar aynı) ...
    
    for i, bina in enumerate(binalar):
        # Sonsuz Döngü
        if bina.z < oyuncu.z - 20:
            bina.z = oyuncu.z + 300 + random.randint(0, 100)
            bina.x = oyuncu.x + (random.choice([-1, 1]) * random.randint(20, 100))
        
        # Mini Harita Mantığı
        # Binanın oyuncuya göre bağıl konumu
        fark_x = (bina.x - oyuncu.x)
        fark_z = (bina.z - oyuncu.z)
        
        # Harita ölçeğine göre küçült (0.002 oranıyla)
        harita_noktasi = harita_noktalari[i]
        harita_noktasi.x = fark_x * 0.002
        harita_noktasi.y = fark_z * 0.002

        # Eğer bina çok uzaktaysa haritada gösterme (Menzil dışı)
        if abs(harita_noktasi.x) > 0.45 or abs(harita_noktasi.y) > 0.45:
            harita_noktasi.visible = False
        else:
            harita_noktasi.visible = True

app.run()
