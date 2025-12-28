import time

# Şarkı sözleri listesi: Her satır yeni bir cümleyi/dizeleri temsil etmelidir.
sarkı_sozleri = [
    "**[LÜTFEN 1. CÜMLEYİ BURAYA YAZIN]**",
    "**[LÜTFEN 2. CÜMLEYİ BURAYA YAZIN]**",
    "**[LÜTFEN 3. CÜMLEYİ BURAYA YAZIN]**",
    "Bu satır 5 saniye sonra görünecek.",
    "Bir sonraki satır için tekrar 5 saniye beklenecek."
    # İhtiyacınız olduğu kadar daha fazla satır ekleyebilirsiniz.
]

# Her cümlenin ekranda kalacağı (veya gösterilmeden önce beklenecek) süre (saniye)
bekleme_suresi = 5

print("Şarkı sözleri başlıyor...")
print("-" * 30)
# time.sleep(1) # Başlangıçta 1 saniye bekleme (isteğe bağlı)

for cumle in sarkı_sozleri:
    # Cümleyi ekrana yazdır
    print(cumle)
    
    # Belirtilen süre kadar bekle
    time.sleep(bekleme_suresi)

print("-" * 30)
print("Şarkı sözleri bitti.")
