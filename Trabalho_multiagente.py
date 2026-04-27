import random
import statistics

ATRIBUTOS = {
    "goleiro": {"velocidade": 12, "forca": 12, "passe": 5, "finalizacao": 1, "defesa": 20},
    "zagueiro": {"velocidade": 8, "forca": 16, "passe": 6, "finalizacao": 3, "defesa": 15},
    "lateral": {"velocidade": 13, "forca": 10, "passe": 10, "finalizacao": 5, "defesa": 11},
    "volante": {"velocidade": 10, "forca": 14, "passe": 11, "finalizacao": 6, "defesa": 13},
    "meia": {"velocidade": 11, "forca": 9, "passe": 14, "finalizacao": 10, "defesa": 7},
    "ponta": {"velocidade": 15, "forca": 8, "passe": 10, "finalizacao": 12, "defesa": 4},
    "centroavante": {"velocidade": 12, "forca": 14, "passe": 8, "finalizacao": 16, "defesa": 3}}

FORMACOES = {
    "4-3-3": ["goleiro","zagueiro","zagueiro","lateral","lateral","meia","meia","volante","ponta","ponta","centroavante"],
    "5-3-2": ["goleiro","zagueiro","zagueiro","zagueiro","lateral","lateral","volante","volante","meia","centroavante","centroavante"],
    "4-4-2": ["goleiro","zagueiro","zagueiro","lateral","lateral","meia","meia","meia","meia","centroavante","centroavante"],
    "3-5-2": ["goleiro","zagueiro","zagueiro","zagueiro","lateral","lateral","volante","meia","meia","centroavante","centroavante"],
    "4-2-3-1": ["goleiro","zagueiro","zagueiro","lateral","lateral","volante","volante","meia","meia","meia","centroavante"],
    "3-4-3": ["goleiro","zagueiro","zagueiro","zagueiro","lateral","lateral","meia","meia","ponta","ponta","centroavante"]}

ESTILO_FORMACAO = {
    "4-3-3": "ofensivo",
    "3-4-3": "ofensivo",
    "4-4-2": "equilibrado",
    "4-2-3-1": "equilibrado",
    "5-3-2": "defensivo",
    "3-5-2": "defensivo"}

CORES = {
    "reset": "\033[0m",
    "azul": "\033[34m"}

class jogador:
    def __init__(self, nome, posição, time):
        self.nome = nome
        self.tipo = posição
        self.time = time

        atributos = ATRIBUTOS[posição]

        self.velocidade = atributos["velocidade"]
        self.forca = atributos["forca"]
        self.passe = atributos["passe"]
        self.finalizacao = atributos["finalizacao"]
        self.defesa = atributos["defesa"]
        self.energia = 100
        
    def decidir_acao(self, tem_bola):
        if not tem_bola:
            return "marcar" 

        i = random.randint(0, 9)
        
        if self.tipo == "centroavante": return "finalizar"
        
        elif self.tipo == "ponta":
            if i < 5: return "driblar"
            elif i < 8: return "chutar"
            else: return "cruzar"
            
        elif self.tipo in ["meia", "volante"]:
            if i < 5: return "passar"
            elif i < 8: return "driblar"
            else: return "chutar"

        elif self.tipo == "volante":
            if i < 5: return "passar"
            elif i <= 8: return "driblar"
            else: return "chutar"

        elif self.tipo == "lateral":
            if i < 4: return "passar"
            elif i <= 8: return "driblar"
            else: return "cruzar"
                    
        elif self.tipo == "zagueiro":
            if i < 5: return "afastar"
            else: return "tocar"

        elif self.tipo == "goleiro":
            if i < 5: return "lançar"
            else: return "tocar"
    
    def reduzir_energia(self, esforço):
        self.energia = max(10, self.energia - esforço)

class Time:
    def __init__(self, nome, formacao):
        self.nome = nome
        self.formacao = formacao
        self.jogadores = []
        self.gols = 0
        self.criar_time()

        self.goleiro = [j for j in self.jogadores if j.tipo == "goleiro"][0]

    def criar_time(self):
        tipos = FORMACOES[self.formacao]

        for i, tipo in enumerate(tipos):
            nome = f"{tipo}_{i+1}"
            self.jogadores.append(jogador(nome, tipo, self))
        
    def mostrar_time(self):
        print(f"\nTime: {self.nome} | Formação: {self.formacao}")
        for j in self.jogadores:
            print(f"{j.nome} - {j.tipo}")

class Partida:
    def __init__(self, time_casa, time_fora):
        self.time_casa = time_casa
        self.time_fora = time_fora
        self.posse_time = time_casa
        self.zona_bola = 2
        self.placar = {time_casa.nome: 0, time_fora.nome: 0}
        self.nomes_zonas = {1: "Defesa", 2: "Meio-Campo", 3: "Ataque"}

        self.dados_posse = {time_casa.nome: [], time_fora.nome: []}
        self.historico_zonas = []

        centroavante_inicial = [j for j in self.posse_time.jogadores if j.tipo == "centroavante"][0]
        self.jogador_com_bola = centroavante_inicial
        
        print(f"\nInício de partida! Saída de bola com {self.posse_time.nome}")
        print(f"{self.jogador_com_bola.nome} no círculo central...")

        self.passar()

    def obter_jogadores_por_zona(self, zonas_alvo):
        mapa_posicoes = {
            1: ["zagueiro", "lateral", "goleiro"],
            2: ["volante", "meia"],
            3: ["centroavante", "ponta"]
        }
        
        tipos_permitidos = []
        for z in zonas_alvo:
            tipos_permitidos.extend(mapa_posicoes[z])
            
        candidatos = [j for j in self.posse_time.jogadores if j.tipo in tipos_permitidos and j != self.jogador_com_bola]
        return random.choice(candidatos) if candidatos else random.choice(self.posse_time.jogadores)
    
    def trocar_posse_por_erro(self):
        self.posse_time = self.time_fora if self.posse_time == self.time_casa else self.time_casa
        
        self.zona_bola = 4 - self.zona_bola 
        
        if self.zona_bola == 1:
            jogador = [j for j in self.posse_time.jogadores if j.tipo in ["zagueiro", "lateral", "goleiro"]]
        elif self.zona_bola == 2:
            jogador = [j for j in self.posse_time.jogadores if j.tipo in ["volante", "meia"]]
        else:
            jogador = [j for j in self.posse_time.jogadores if j.tipo in ["centroavante", "ponta"]]

        self.jogador_com_bola = random.choice(jogador)
        
        print(f"Troca de posse de bola: {self.posse_time.nome} recuperou na sua {self.nomes_zonas[self.zona_bola]}!")
        print(f"Bola agora com {self.jogador_com_bola.nome} ({self.jogador_com_bola.tipo})")

    def afastar(self):
            estilo = ESTILO_FORMACAO[self.posse_time.formacao]

            bonus_afastar = 1.2 if estilo == "defensivo" else 1.0
            
            nova_zona = min(3, self.zona_bola + int(random.randint(1, 2) * bonus_afastar))
            nova_zona = min(3, self.zona_bola + random.randint(1, 2))
            if random.random() > 0.5:
                print(f"O próprio time recuperou a segunda bola na zona {self.nomes_zonas[nova_zona]}!")
                self.zona_bola = nova_zona
                tipos_alvo = ["meia", "centroavante", "ponta"]
                self.jogador_com_bola = random.choice([j for j in self.posse_time.jogadores if j.tipo in tipos_alvo])

            else:
                print(f"O adversário dominou o rebote na zona {self.nomes_zonas[nova_zona]}.")
                
                self.posse_time = self.time_fora if self.posse_time == self.time_casa else self.time_casa
                
                self.zona_bola = 4 - nova_zona
                
                tipos_alvo = ["zagueiro", "lateral", "volante"]
                self.jogador_com_bola = random.choice([j for j in self.posse_time.jogadores if j.tipo in tipos_alvo])

            print(f"Bola agora com {self.jogador_com_bola.nome} ({self.jogador_com_bola.tipo})")
   
    def passar(self):

        estilo = ESTILO_FORMACAO[self.posse_time.formacao]
        modificador_estilo = 0
        
        if estilo == "ofensivo" and self.zona_bola == 1:
            modificador_estilo = -3 
        elif estilo == "defensivo" and self.zona_bola == 1:
            modificador_estilo = +2 

        fadiga = self.jogador_com_bola.energia / 100
        limite_sucesso = (self.jogador_com_bola.passe + modificador_estilo) * fadiga


        if random.randint(1, 20) > limite_sucesso:
            print(f"{self.jogador_com_bola.nome} (Energia: {self.jogador_com_bola.energia}%) Errou o passe!")
            self.trocar_posse_por_erro()
            return
        
        self.jogador_com_bola.reduzir_energia(2)
        
        if self.zona_bola == 2:
            i = random.randint(1,3)
            if i == 1:
                destino = self.obter_jogadores_por_zona([1])
                print(f"Passe para trás! {destino.nome} recebeu na defesa.")
                self.zona_bola = 1
            elif i == 2: 
                destino = self.obter_jogadores_por_zona([2])
                print(f"Passe lateral no meio com {destino.nome}.")
            else:
                destino = self.obter_jogadores_por_zona([3])
                print(f"Passe em profundidade para {destino.nome}!")
                self.zona_bola = 3

        elif self.zona_bola == 1:
            i = random.randint(1,3)
            if i == 1:
                destino = self.posse_time.goleiro
                print(f"Recuou todo o jogo para o goleiro {destino.nome}.")
            if i == 2:
                destino = self.obter_jogadores_por_zona([1])
                print(f"O jogador passou a bola para o lado para o {destino.nome}")
            else:
                destino = self.obter_jogadores_por_zona([2])
                print(f"Saiu jogando para o meio com {destino.nome}.")
                self.zona_bola = 2


        elif self.zona_bola == 3:
            i = random.randint(1,2)
            if i == 1:
                destino = self.obter_jogadores_por_zona([2])
                print(f"O jogador passou a bola para tras para o {destino.nome}")
                self.zona_bola = 2
            if i == 2:
                destino = self.obter_jogadores_por_zona([3])
                print(f"O jogador passou a bola para o lado para o {destino.nome}")


        self.jogador_com_bola = destino

    def simular_turno(self):
        atual = self.jogador_com_bola
        time_atual = self.posse_time

        posse_casa = 1 if self.posse_time == self.time_casa else 0
        self.dados_posse[self.time_casa.nome].append(posse_casa)
        self.historico_zonas.append(self.zona_bola)

        acao = atual.decidir_acao(tem_bola=True)
        
        print(f"\n{CORES['azul']}⚽ NOVO LANCE {CORES['reset']}| {time_atual.nome} |  {self.nomes_zonas[self.zona_bola]} | {atual.nome} ({atual.tipo})")

        if acao in ["passar", "tocar"]:
            self.passar()
        
        elif acao == "driblar":
            print(f"{atual.nome} tentou o drible!")
            
            if random.randint(1, 20) <= atual.velocidade:
                if self.zona_bola < 3:
                    self.zona_bola += 1
                print(f"Driblou com sucesso! Avançou para o {self.nomes_zonas[self.zona_bola]}.")
                self.passar()
            else:
                print(f"{atual.nome} foi desarmado!")
                self.trocar_posse_por_erro()
            
        elif acao in ["chutar", "finalizar"]:
            print(f"{atual.nome} soltou a bomba!")
            
            time_defensor = self.time_fora if self.posse_time == self.time_casa else self.time_casa
            
            if random.randint(1, 1000) > 995: 
                print(f"GOOOOOOOOOL DO {self.posse_time.nome}!")
                self.placar[self.posse_time.nome] += 1
                self.posse_time = time_defensor
                self.zona_bola = 2
                self.jogador_com_bola = [j for j in self.posse_time.jogadores if j.tipo == "centroavante"][0]
                print(f"Reinício de jogo: Saída com {self.jogador_com_bola.nome}")

            else:
                print(f"Chutou para fora! Tiro de meta para o {time_defensor.nome}.")
                
                self.posse_time = time_defensor
                self.zona_bola = 1
                self.jogador_com_bola = self.posse_time.goleiro
                
                print(f"{self.jogador_com_bola.nome} posiciona a bola para o tiro de meta.")
                self.afastar()

        elif acao == "cruzar":
            print(f"{atual.nome} cruzou a bola na área!")
            self.zona_bola = 3
            destino = self.obter_jogadores_por_zona([3])
            print(f"A bola viajou até {destino.nome}!")
            self.jogador_com_bola = destino

        elif acao in ["afastar", "lançar"]:
            print(f"{atual.nome} deu um CHUTÃO para frente para afastar o perigo!")
            self.afastar()

        posse_casa = 1 if self.posse_time == self.time_casa else 0
        self.dados_posse[self.time_casa.nome].append(posse_casa)
        self.historico_zonas.append(self.zona_bola)
            
resultados_gols_casa = []
resultados_posse_casa = []

# Rodando a simulação 50 vezes automaticamente
all_stats = {
    "gols_casa": [],
    "gols_fora": [],
    "posse_casa": [],
    "posse_fora": [],
    "vitorias_casa": 0,
    "vitorias_fora": 0,
    "empates": 0
}

n_partidas = 50
print("Iniciando bateria de 50 simulações...")

for i in range(50):
    time_a = Time("Flamengo", "3-5-2")
    time_b = Time("Palmeiras", "3-5-2")
    jogo = Partida(time_a, time_b)
    
    for _ in range(1200):
        jogo.simular_turno()

    gols_a = jogo.placar[time_a.nome]
    gols_b = jogo.placar[time_b.nome]
    all_stats["gols_casa"].append(jogo.placar[time_a.nome])
    all_stats["gols_fora"].append(jogo.placar[time_b.nome])
    
    posse_a = (sum(jogo.dados_posse[time_a.nome]) / len(jogo.dados_posse[time_a.nome])) * 100
    all_stats["posse_casa"].append(posse_a)
    all_stats["posse_fora"].append(100 - posse_a)

    if gols_a > gols_b:
        all_stats["vitorias_casa"] += 1
    elif gols_b > gols_a:
        all_stats["vitorias_fora"] += 1
    else:
        all_stats["empates"] += 1

percentual_vitoria_casa = (all_stats["vitorias_casa"] / n_partidas) * 100
percentual_vitoria_fora = (all_stats["vitorias_fora"] / n_partidas) * 100
percentual_empate = (all_stats["empates"] / n_partidas) * 100

print("\n" + "="*45)
print("📊 ANÁLISE COMPARATIVA FINAL")
print(f"{'Métrica':<20} | {'Casa':<10} | {'Fora':<10}")
print("-" * 45)
print(f"{'Média de Gols':<20} | {round(statistics.mean(all_stats['gols_casa']), 2):<10} | {round(statistics.mean(all_stats['gols_fora']), 2):<10}")
print(f"{'Variância de Gols':<20} | {round(statistics.variance(all_stats['gols_casa']), 2):<10} | {round(statistics.variance(all_stats['gols_fora']), 2):<10}")
print(f"{'Média de Posse':<20} | {round(statistics.mean(all_stats['posse_casa']), 2):<7}% | {round(statistics.mean(all_stats['posse_fora']), 2):<7}%")
print("-" * 45)
print(f"Vitórias Casa: {all_stats['vitorias_casa']} ({percentual_vitoria_casa}%)")
print(f"Vitórias Fora: {all_stats['vitorias_fora']} ({percentual_vitoria_fora}%)")
print(f"Empates: {all_stats['empates']} ({percentual_empate}%)")
print("="*45)