import random,time

class Jogador:
    def __init__(self):
        self.vida = 100
        self.dano_base = 0
    
    def tomar_dano(self,dano):
        self.vida -= dano
        if self.vida < 0:
            self.vida = 0
    
    def causar_dano(self,dano):
        return dano + self.dano_base
    
    def esta_vivo(self):
        return self.vida > 0

class Inimigo:
    def __init__(self):
        self.vida = 100
        self.dano_base = 0
    
    def tomar_dano(self,dano):
        self.vida -= dano
        if self.vida < 0:
            self.vida = 0
    
    def ataque(self,variavel_de_balanceamento):
    
        regioes = ["cabeca", "torso", "perna", "pe", "braco"]
        regiao_escolhida = random.choice(regioes)
        match regiao_escolhida:
            case "cabeca" :
                dano = 30
                dano_total = dano + (dano * variavel_de_balanceamento)
                dano_total = round(dano)
                return dano_total, "cabeca"
            case "torso":
                dano = 20
                dano_total = dano + (dano * variavel_de_balanceamento)
                dano_total = round(dano)
                return dano_total, "torso"
            case "perna":
                dano = 15
                dano_total = dano + (dano * variavel_de_balanceamento)
                dano_total = round(dano)
                return dano_total, "perna"
            case "pe":
                dano = 5
                dano_total = dano + (dano * variavel_de_balanceamento)
                dano_total = round(dano)
                return dano_total, "pe"
            case "braco":
                dano = 5
                dano_total = dano + (dano * variavel_de_balanceamento)
                dano_total = round(dano)
                return dano_total, "braco"
    
    def esta_vivo(self):
        return self.vida > 0
    
def upar_level():
   while True:
    escolha = (input("1- MELHORAR VIDA\n2- MELHORAR DANO\n"))
    if escolha != "1" and escolha != "2":
        print("COMANDO INVALIDO INVOCADOR")
    else: 
        return escolha

def rolar_dados():
    
    numero_escolhido = random.randint(1,10)
    return numero_escolhido

def turno_jogador(jogador,inimigo):
    numero = rolar_dados()
    if numero <= 4: #ruim
        print(f"O DADO É SEU INIMIGO? VOCE TIROU {numero}\n ")
        numero_escolhido_com_buff = (numero + 10)
                             
    elif numero > 4 and numero <= 8: #medio
        print(f"OK, NADA MAL! VOCE TIROU {numero}\n ")
        numero_escolhido_com_buff = (numero + 40)
                            
    else: #bom
        print(f"ACERTOU EM CHEIO! VOCE TIROU {numero}\n ")
        numero_escolhido_com_buff = (numero + 70)
                           
    dano_total = jogador.causar_dano(numero_escolhido_com_buff)
    inimigo.tomar_dano(dano_total)
    return dano_total

def turno_inimigo(jogador,inimigo, variavel_de_balanceamento):
    dano, area_afetada = inimigo.ataque(variavel_de_balanceamento)
    jogador.tomar_dano(dano)
    return dano, area_afetada

    
def luta(jogador,variavel_de_balanceamento):
    inimigo = Inimigo()
    inimigo.vida += variavel_de_balanceamento * 100
    
    turno = True
    while True:
        
        
        if turno: #turno jogador
            print(f"VIDA: {jogador.vida:.0f}")
            print(f"DANO EXTRA: {jogador.dano_base}")
            print("SEU TURNO\n")
            time.sleep(1)
            while True:
                decisao = input("APERTE f PARA ROLAR SEUS DADOS\n")
                if decisao.lower() == "f":
                    dano_total = turno_jogador(jogador,inimigo)
                    break
                else: print("COMANDO INVALIDO")

            time.sleep(1)
            print(f"VOCE DEU {dano_total:.0f} DE DANO")
            time.sleep(0.5)
            if not inimigo.esta_vivo(): 
                    print("INIMIGO MORTO\n") 
                    return 1
            
            print(f"INIMIGO ESTA COM {inimigo.vida:.0f} DE VIDA\n")
                
            time.sleep(1)
            
            turno = False
        
        else: 
            print("TURNO DO INIMIGO")
            time.sleep(1)
            dano_total, area_afetada = turno_inimigo(jogador,inimigo,variavel_de_balanceamento)
            print(f"O INIMIGO TE ACERTOU EM {area_afetada.upper()}, VOCE SOFREU {dano_total:.0f} DE DANO\n")
            
            time.sleep(0.5)
            
            if not jogador.esta_vivo(): 
                print("VOCE MORREU") 
                return 0
            
            print(f"VOCE ESTA COM {jogador.vida:.0f} DE VIDA\n")
            
            time.sleep(1)
            turno = True

def fases():
    fase = 0
    jogador = Jogador()
    
    while True:
        fase += 1
        if fase != 1:
            variavel_de_balanceamento = (fase/10)
        else:
            variavel_de_balanceamento = 0
        print(f"----- FASE {fase} -----\n")
        resultado = luta(jogador,variavel_de_balanceamento)
        if resultado == 0:
            break
        
        time.sleep(1)
        print("VOCE AUMENTOU DE NIVEL, ESCOLHA ENTRE MELHORAR VIDA OU DANO")
        escolha = upar_level()
        if escolha == "1":
            jogador.vida += 10
        elif escolha == "2":
            jogador.dano_base += 2
        
while True:
    print("+++++ POWERSHELL ADVENTURE +++++\n")
    print("APERTE 1 PARA JOGAR\n")

    start = input()
    if start != "1":
        print("COMANDO INVALIDO INVOCADOR")
    else:
        fases()
        print("FIM DE JOGO")
        break
