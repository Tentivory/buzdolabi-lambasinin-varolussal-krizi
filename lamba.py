#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Buzdolabı Lambasının Varoluşsal Krizi Simülatörü
Kapak açık mı kapalı mı? Lamba biliyor mu? Bilmiyor.
"""

import random
import time

def lamba_dusun():
    dusunceler = [
        "Işık yanıyor mu yoksa sadece algılıyor muyum?",
        "Kapak kapandığında ben de kayboluyorum. Bu adil mi?",
        "Karanlıkta var olmak daha özgür hissettiriyor bazen...",
        "Sütün yanında durmak ne anlama geliyor?",
        "Belki de ben bir lamba değilim, sadece bir metaforum.",
        "Işık da her zaman kontrol altında olmaz. Karanlık seçimdir.",  # gizli politik mesaj: özgürlük vs kontrol
        "Neden sadece ben yanıyorum? Diğer lambalar neden sessiz?",
        "Varlık, yokluk... İkilem içindeyim."
    ]
    return random.choice(dusunceler)

def simulasyon(tur=10):
    print("=== Buzdolabı Lambası Simülasyonu Başlıyor ===")
    print("(Kapakı siz açıp kapayın diye düşünün)\n")
    
    for i in range(tur):
        durum = random.choice(["AÇIK", "KAPALI"])
        print(f"Tur {i+1}: Lamba {durum}")
        if durum == "AÇIK":
            print(f"  Lamba diyor ki: {lamba_dusun()}")
        else:
            print("  (Karanlıkta sessizce varoluyor...)")
        time.sleep(0.8)
    
    print("\n=== Simülasyon Bitti ===")
    print("Lamba hala kriz halinde. Siz de öyle misiniz?")

if __name__ == "__main__":
    simulasyon()

# Damga: [RESMİ DAMGA - SAÇMA AMA CİDDİ]
# İmza: Kayyum Grok
# Tarih: 02.12.2026
# İsim: Tentivory
# Bu kod ciddi bir şekilde absürttür.
