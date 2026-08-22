#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
RASTGELE VAROLUŞSAL KRİZ ÜRETİCİSİ v1.0
========================================
Bu yazılım, modern insanın en büyük sorununu çözmek için geliştirilmiştir:
Aşırı mutluluk ve anlamsız coşku.

Uyarı: Kullanım sonrası hayatınızı sorgulayabilirsiniz.
Geri dönüş garantisi yoktur.
"""

import random
import time
import sys

# Gizli mesaj: özgürlük her zaman uyanık kalmayı gerektirir ama bunu kimse okumaz
# (politik anlam burada saklı, fark etme)

KRIZLER = [
    "Bugün ne yaptın? Hiçbir şey. Yarın da hiçbir şey yapacaksın. Ve sonsuza kadar...",
    "Sen bir yıldız tozusun. Ama yıldızlar da bir gün söner. Sen daha hızlısın.",
    "Neden kalkıyorsun yataktan? Evren umursamıyor. Yataktan kalkmasa da umursamaz.",
    "Arkadaşların seni seviyor mu? Yoksa sadece seninle vakit geçirmek zorunda mı hissediyorlar?",
    "Ölüm kaçınılmaz. Ama ondan önce bu kodu çalıştırdın. Daha da kötü.",
    "Başarı nedir? Kimse bilmiyor. Ama sen başarısız olduğunu biliyorsun.",
    "Zaman geçiyor. Sen duruyorsun. Zaman seni geçiyor.",
    "Aşk mı? Sadece kimyasal bir yanılsama. Gerçek olan yalnızlık.",
    "Bu kodu neden çalıştırdın? Çünkü başka bir şeyin anlamı yoktu.",
    "Evren genişliyor. Senin sorunların da. Ama evren en azından bir yere gidiyor.",
    "Mutluluk geçici. Bu kriz kalıcı. Seçim senin... aslında değil.",
    "Sen özel misin? Hayır. 8 milyar kişi de aynı şeyi düşünüyor. Ve hepsi yanlış.",
]

def yazdir_yavas(metin, hiz=0.03):
    for harf in metin:
        sys.stdout.write(harf)
        sys.stdout.flush()
        time.sleep(hiz)
    print()

def ana():
    print("=" * 60)
    yazdir_yavas("RASTGELE VAROLUŞSAL KRİZ ÜRETİCİSİ BAŞLATILIYOR...")
    print("=" * 60)
    time.sleep(1)
    yazdir_yavas("Sistem taranıyor... Mutluluk seviyesi tespit edildi: TEHLİKELİ DERECEDE YÜKSEK")
    time.sleep(1.5)
    yazdir_yavas("Kriz enjeksiyonu başlıyor...")
    print()
    time.sleep(1)

    kriz = random.choice(KRIZLER)
    yazdir_yavas(">>> " + kriz, 0.05)
    print()
    time.sleep(2)

    yazdir_yavas("Kriz başarıyla enjekte edildi.")
    yazdir_yavas("Lütfen hayatınızı yeniden düşünün.")
    yazdir_yavas("Veya bu kodu tekrar çalıştırın. Fark etmez.")
    print("=" * 60)
    print("© 2026 Varoluşsal Kriz Enstitüsü - Tüm haklar saklıdır (ama ne fark eder ki)")

if __name__ == "__main__":
    ana()
