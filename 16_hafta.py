import turtle
import random
import time

# --- EKRAN AYARLARI ---
s = turtle.Screen()
s.setup(1000, 700)
s.bgcolor("#0a0a0a")  # Derin siyah arka plan (renkleri patlatır)
s.title("Turbo Turtle Maratonu 2025")
s.tracer(0)


# --- STADYUM VE SEYİRCİLER ---
def stadyum_kur():
    cizici = turtle.Turtle()
    cizici.speed(0)
    cizici.hideturtle()

    # Pist
    cizici.penup()
    cizici.goto(-480, 200)
    cizici.color("#1a1a1a")
    cizici.begin_fill()
    for _ in range(2):
        cizici.forward(960)
        cizici.right(400)
    cizici.end_fill()

    # Neon Seyirciler (Çok daha canlı renkler)
    neon_renkler = ["#FF00FF", "#00FFFF", "#FFFF00", "#FF0000", "#00FF00", "#FF8000", "#FF007F"]
    for y in [240, 270, 300, -240, -270, -300]:
        for x in range(-480, 480, 20):
            cizici.penup()
            cizici.goto(x + random.randint(-8, 8), y)
            cizici.dot(random.randint(4, 7), random.choice(neon_renkler))

    # Dama Desenli Bitiş Çizgisi
    cizici.penup()
    cizici.goto(350, 200)
    cizici.color("white")
    cizici.pensize(8)
    cizici.pendown()
    cizici.goto(350, -200)


stadyum_kur()


# --- YARIŞÇI SINIFI ---
class Yarisci(turtle.Turtle):
    def __init__(self, renk, y_konum, isim):
        super().__init__(shape="turtle")
        self.color(renk)
        self.shapesize(1.5)
        self.penup()
        self.goto(-400, y_konum)
        self.isim = isim
        self.hiz_pot = random.uniform(2.8, 3.2)  # Birbirine çok yakın hızlar
        self.kalan_yol = 750

    def hareket_et(self, en_gerideki, en_ondeki):
        # Akıllı Hız Dengesi (Last Place Buff)
        hiz = self.hiz_pot + random.uniform(-0.5, 0.5)

        if self.xcor() <= en_gerideki:
            hiz += 0.4  # Arkadakine gizli destek
        if self.xcor() >= en_ondeki and self.xcor() > 0:
            hiz -= 0.2  # Öndekine rüzgar direnci

        # Rastgele "Nitro" Atakları
        if random.random() < 0.01:
            hiz += 12  # Kısa süreli patlama

        self.forward(hiz)
        self.kalan_yol = max(0, int(350 - self.xcor()))

        # Arkada renkli iz bırakma
        if random.random() < 0.15:
            self.dot(4, self.color()[0])


# --- YARIŞÇI LİSTESİ (En Canlı Renkler) ---
# Neon Cyan, Neon Pembe, Neon Yeşil, Neon Turuncu
neon_palet = ["#00FFFF", "#FF00FF", "#39FF14", "#FF5F1F"]
isimler = ["CYBER-T", "NEON-SPEED", "BIO-HACK", "TURBO-FLARE"]
yariscilar = []

for i in range(4):
    yariscilar.append(Yarisci(neon_palet[i], 150 - (i * 100), isimler[i]))

# --- ARAYÜZ (SAYAÇ VE SKOR) ---
hud = turtle.Turtle()
hud.hideturtle()
hud.penup()
hud.color("white")

# --- OYUN DÖNGÜSÜ ---
oyun_aktif = True
while oyun_aktif:
    hud.clear()

    # Koordinatları topla
    x_listesi = [y.xcor() for y in yariscilar]
    en_arka = min(x_listesi)
    en_on = max(x_listesi)

    for y in yariscilar:
        y.hareket_et(en_arka, en_on)

        # Anlık Mesafe Sayacı (HUD)
        # Her yarışçının kendi yanına veya üstüne yazabiliriz
        index = yariscilar.index(y)
        hud.goto(-480, 320 - (index * 25))
        hud.color(y.pencolor())
        hud.write(f"► {y.isim}: {y.kalan_yol}m", font=("Verdana", 10, "bold"))

        # Bitiş Kontrolü
        if y.xcor() >= 350:
            # Kazanan Kutlaması
            hud.goto(-200, 0)
            hud.color("white")
            hud.write(f"ŞAMPİYON: {y.isim}", font=("Verdana", 40, "bold"))
            for _ in range(36):  # Kendi etrafında döner
                y.right(10)
                s.update()
                time.sleep(0.01)
            oyun_aktif = False
            break

    s.update()
    time.sleep(0.01)  # Gözle takip edebilmek için küçük bir yavaşlatma

s.mainloop()