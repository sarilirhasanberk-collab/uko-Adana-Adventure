from gtts import gTTS
import os

print("Final bölümü sesleri hazırlanıyor Kirve...")

replikler = {
    # Şüko Replikleri
    "suko_giris.mp3": "Ben geldim! Emaneti olan şehre geri döner. Adana, babasını özlemiş!",
    "suko_saldir.mp3": "Yıkıl karşımdan!",
    "suko_vur.mp3": "Allahına kavuş!",
    "suko_ah.mp3": "Ah! Yaşlandık be...",
    
    # Düşman Replikleri
    "dusman_gordu.mp3": "Olamaz! Şüko dönmüş! Dalın beyler!",
    "dusman_oldu.mp3": "Affet abi...",
    
    # Boss (Hain Cabbar)
    "boss_giris.mp3": "Hoşgeldin ihtiyar. Ama bu mahalle artık benim. Devir değişti!",
    "boss_olum.mp3": "Bileğimi büktün... Hakkını helal et reis.",
    
    # DRAMATİK FİNAL (Mektup)
    "final_mektup.mp3": "Torunlarım... Ben size temiz bir gelecek bırakmak için ellerimi kirlettim. Bu şehri size emanet ediyorum. Dedeniz Şüko, efsane olarak hatırlanacak. Elveda..."
}

for dosya, metin in replikler.items():
    try:
        tts = gTTS(text=metin, lang='tr')
        tts.save(dosya)
        print(f"✅ {dosya} hazır.")
    except:
        pass

print("Tamamdır! Şimdi büyük oyunu başlatabilirsin.")