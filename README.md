# ⚽ Simulador de Futebol - Match Engine (Python)

Um motor de simulação de partidas de futebol baseado em turnos e estatísticas, construído inteiramente em Python. O sistema modela jogadores com atributos individuais, táticas de equipe, e um campo dividido em zonas, calculando o desenrolar das jogadas através de probabilidades e desgaste físico.

## 🚀 O Problema que Resolve

Desenvolvido para testar e analisar estatisticamente o impacto de diferentes formações táticas (ex: 4-3-3 ofensivo vs 5-3-2 defensivo) no resultado de uma partida. Ideal para estudos de probabilidade, lógica orientada a objetos e modelagem de sistemas complexos de RPG ou jogos de simulação esportiva.

## ✨ Funcionalidades (Features)

* **Atributos de Jogadores:** Cada posição (Goleiro, Zagueiro, Volante, etc.) possui atributos únicos de Velocidade, Força, Passe, Finalização e Defesa.
* **Sistema de Zonas:** O campo é dividido logicamente em Defesa, Meio-Campo e Ataque, influenciando as opções de passe e o comportamento dos jogadores.
* **Desgaste Físico (Fadiga):** Jogadores iniciam com 100% de energia. Ações no jogo reduzem essa energia, o que impacta negativamente a taxa de sucesso de passes e jogadas futuras.
* **Estilos de Formação:** Formações possuem estilos inerentes (ofensivo, defensivo, equilibrado) que aplicam bônus ou penalidades nas rolagens de dados (RNG) para manter a posse de bola.
* **Inteligência de Decisão:** Algoritmo que define a ação do jogador (driblar, passar, cruzar, chutar ou afastar) com base na sua posição de ofício e na zona atual do campo.
* **Bateria Estatística (Batch Simulation):** Simula automaticamente 50 partidas consecutivas e gera um relatório analítico contendo média de gols, posse de bola, taxa de vitórias e variância estatística.

## 🛠️ Tecnologias Utilizadas
* **Python 3.x:** Linguagem base da simulação.
* **random (Built-in):** Motor de RNG (Random Number Generator) para definir o sucesso das ações, passes e finalizações.
* **statistics (Built-in):** Utilizado para o cálculo de média e variância dos dados gerados nas 50 simulações.

## ⚙️ Como Executar o Projeto

**1. Clone o repositório:**

```bash
git clone https://github.com/uemuralc/Simulacao-futebol
cd Simulacao-futebol
```

**2. Execute a simulação:**

O projeto utiliza apenas a biblioteca padrão do Python, não sendo necessário nenhum pip install.

```Bash
python Trabalho_multiagente.py
```

## 🏗️ Arquitetura do Software

**O código foi construído aplicando forte Orientação a Objetos (POO):**

**jogador (Entidade):** Armazena os atributos, energia atual e possui o método decidir_acao() que atua como a "mente" do atleta.

**Time (Agregador):** Instancia os jogadores automaticamente com base na string de formação escolhida (ex: "3-5-2").

**Partida (Controller/Engine):** Lida com o "loop do jogo". Controla a posse de bola, a zona atual do campo, executa as ações simuladas, verifica o sucesso das rolagens de dados e contabiliza os eventos para a geração das estatísticas finais.

## 📊 Exemplo de Saída Estatística

**Ao final da execução, o script gera um relatório comparativo detalhado:**

| Métrica | Casa | Fora |
| :--- | :--- | :--- |
| **Média de Gols** | 1.02 | 1.02 |
| **Variância de Gols** | 1.04 | 0.96 |
| **Média de Posse** | 50.0% | 50.0% |

**Resumo das 50 Simulações:**
* 🏆 **Vitórias Casa:** 16 (32.0%)
* ✈️ **Vitórias Fora:** 15 (30.0%)
* 🤝 **Empates:** 19 (38.0%)
