# CASINO ROYALE - Proyecto POO Mejorado
import random

class Tragamonedas:
    simbolos=["🍒","🔔","💎","🍀","⭐","7️⃣"]

    def __init__(self,nombre,creditos):
        self.nombre=nombre
        self._creditos=creditos
        self._total_apostado=0
        self._total_ganado=0

    def mostrar(self):
        estado=f"S/ {self._creditos}" if self._creditos>0 else "SIN CRÉDITOS"
        print(f"\n🎰 {self.nombre} - {estado}")

    def girar(self):
        resultado=random.choices(self.simbolos,k=3)
        print("[ "+"  ".join(resultado)+" ]")
        return resultado

    def jugar(self,apuesta):
        if apuesta<=0:
            print("Apuesta inválida"); return
        if apuesta>self._creditos:
            print("Créditos insuficientes"); return
        self._creditos-=apuesta
        self._total_apostado+=apuesta
        r=self.girar()
        if len(set(r))==1:
            premio=apuesta*10
            self._creditos+=premio
            self._total_ganado+=premio
            print(f"🎉 Jackpot S/ {premio}")
        elif len(set(r))==2:
            premio=apuesta*2
            self._creditos+=premio
            self._total_ganado+=premio
            print(f"✨ Premio S/ {premio}")
        else:
            print("😢 Perdiste")

    def estadisticas(self):
        print(f"{self.nombre}: Apostado={self._total_apostado} Ganado={self._total_ganado} Créditos={self._creditos}")

class TragamonedasFrutas(Tragamonedas):
    simbolos=["🍒","🍋","🍊","🍇","🍓","🍉"]

class TragamonedasClasica(Tragamonedas):
    simbolos=["7️⃣","💎","🔔","⭐","💰","🎰"]

class TragamonedasMundial(Tragamonedas):
    simbolos=["🇵🇪","🇦🇷","🇧🇷","🇫🇷","🇪🇸","🏆"]
    def jugar(self,apuesta):
        if apuesta>self._creditos or apuesta<=0:
            print("Apuesta inválida"); return
        self._creditos-=apuesta
        self._total_apostado+=apuesta
        r=self.girar()
        if len(set(r))==1:
            premio=apuesta*15
            self._creditos+=premio
            self._total_ganado+=premio
            print(f"🏆 Triplete S/ {premio}")
        elif "🇵🇪" in r:
            self._creditos+=apuesta
            print("🇵🇪 Recuperas tu apuesta")
        elif len(set(r))==2:
            premio=apuesta*2
            self._creditos+=premio
            self._total_ganado+=premio
            print(f"⚽ Premio S/ {premio}")
        else:
            print("😢 Perdiste")

def jugar(maquina):
    while maquina._creditos>0:
        maquina.mostrar()
        try:
            a=int(input("Apuesta (0 volver): "))
        except ValueError:
            continue
        if a==0:
            break
        maquina.jugar(a)

casino=[
    TragamonedasFrutas("La Frutal",200),
    TragamonedasClasica("La Clásica",300),
    TragamonedasMundial("Mundial 2026",150)
]

while True:
    print("\n=== CASINO ROYALE ===")
    for i,m in enumerate(casino,1):
        print(f"{i}. {m.nombre}")
    print("4. Estadísticas")
    print("5. Salir")
    op=input("Opción: ")
    if op=="1": jugar(casino[0])
    elif op=="2": jugar(casino[1])
    elif op=="3": jugar(casino[2])
    elif op=="4":
        for m in casino: m.estadisticas()
    elif op=="5":
        break
