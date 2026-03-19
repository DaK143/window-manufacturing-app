#!/usr/bin/env python3

def main():
    print("Akna tootmise kalkulaator")
    print("-" * 30)
    
    # Küsi kasutajalt erisoove
    special_request = input("Kas on erisoove? (vabas tekstis, Enter kui pole): ")
    
    # Küsime kasutajalt sisendit
    window_type = input("Akna tüüp (A või TA): ").strip().upper()
    
    try:
        width = int(input("Laius (mm): "))
        height = int(input("Kõrgus (mm): "))
        tk = int(input("TK (mm): "))
        while True:
            kasi = input("Käsi (P või V): ").strip().upper()
            if kasi in ['P', 'V']:
                break
            print("Viga: Palun sisestage 'P' või 'V'.")
    except ValueError:
        print("Viga: Palun sisestage kehtivad numbrilised võõrtused.")
        return
    
    # Arvutame raami mõõdud
    if window_type == "A":
        raam_L = width - 86
        raam_H = height - 96
    elif window_type == "TA":
        raam_L = (width - 80) / 2
        raam_H = height - 96
    else:
        print("Viga: Vale akna tüüp. Palun sisestage 'A' või 'TA'.")
        return
    
    # Arvutame klaasi mõõdud
    klaas_L = raam_L - 100
    klaas_H = raam_H - 100
    
    # Kontrolli erisoove
    skip_glass_strips = False
    if special_request:
        # Klaasiliistude töötlemine
        if any(word in special_request for word in ["klaasiliist", "liist", "liistud", "liistudeta"]):
            if "ilma" in special_request:
                print("Klaasiliiste ei kuvata.")
                skip_glass_strips = True
            elif any(char.isdigit() for char in special_request):
                print("Klaasiliistude info tekstina: ", special_request)
        
        # Kitsama raami töötlemine
        if "kitsam" in special_request:
            raam_L -= 10
            klaas_L += 10

    # Valideerime mõõdud
    if raam_L <= 0 or raam_H <= 0 or klaas_L <= 0 or klaas_H <= 0:
        print("Viga: sisestatud mõõtudega ei ole võimalik akent arvutada.")
        return

    # Arvutame detailid
    # Vertikaalsed osad
    vert_uh = raam_L - 100
    vert_ah = height - 50
    vert_vert = raam_L - 86

    # Raami osad
    frame_uh = raam_L
    frame_ah = raam_H
    frame_vert = raam_L

    # Klaasi triibud
    glass_hor = raam_L - 100 + 4
    glass_vert = raam_H - 100 + 4

    # Väljastame tulemused
    print("\n" + "=" * 30)
    print("TULEMUSED")
    print("=" * 30)
    
    print("\nRaami mõõdud:")
    print(f"  Laius (raam_L): {int(raam_L)} mm")
    print(f"  Kõrgus (raam_H): {int(raam_H)} mm")
    
    print("\nKlaasi mõõdud:")
    print(f"  Laius (klaas_L): {int(klaas_L)} mm")
    print(f"  Kõrgus (klaas_H): {int(klaas_H)} mm")
    
    # Väljasta erisoov lõpus
    if special_request:
        print("\nErisoov: ", special_request)
    
    print("\nVertikaalsed osad:")
    if vert_uh > 0:
        print(f"  ÜH: {int(vert_uh)} mm (tk: 1)")
    if vert_ah > 0:
        print(f"  AH: {int(vert_ah)} mm (tk: 2)")
    if vert_vert > 0:
        print(f"  VERT: {int(vert_vert)} mm (tk: 1)")

    print("\nRaami osad:")
    if frame_uh > 0:
        print(f"  ÜH: {int(frame_uh)} mm (tk: 1)")
    if frame_ah > 0:
        print(f"  AH: {int(frame_ah)} mm (tk: 2)")
    if frame_vert > 0:
        print(f"  VERT: {int(frame_vert)} mm (tk: 1)")

    # Klaasi triibud ainult kui pole "ilma klaasiliistudeta"
    if not skip_glass_strips:
        print("\nKlaasi triibud:")
        if glass_hor > 0:
            print(f"  HOR: {int(glass_hor)} mm (tk: 2)")
        if glass_vert > 0:
            print(f"  VERT: {int(glass_vert)} mm (tk: 2)")
    
    print("\n" + "=" * 30)

if __name__ == "__main__":
    main()