"""
QUANTUM PORTFOLIO OPTIMIZER (VQE)
---------------------------------
Author: Evan | Platform: Termux
Objective: Use VQE principles to minimize investment risk.
Tech Stack: Pure Python (Linear Algebra & Calculus)
"""

import math
import random

class VQEOptimizer:
    def __init__(self, assets, returns, cov_matrix, risk_lambda=0.5):
        self.assets = assets
        self.returns = returns
        self.cov = cov_matrix
        self.risk_lambda = risk_lambda # Fator de aversão ao risco
        
        # Número de ativos
        self.n_assets = len(assets)
        print(f"🌌 Iniciando Otimização Quântica para {self.n_assets} ativos: {', '.join(self.assets)}")

    def calculate_hamiltonian_cost(self, theta):
        """
        Mapeia o ângulo quântico (theta) para pesos da carteira (weights)
        e calcula a Energia (Custo) = Risco - Retorno
        """
        # Simulação de um circuito de 1 Qubit onde |theta| define a alocação
        # w0 = cos^2(theta), w1 = sin^2(theta) -> Garante que w0 + w1 = 1
        w0 = math.cos(theta) ** 2
        w1 = math.sin(theta) ** 2
        
        # Se for mais de 2 ativos, normalizamos, mas aqui focamos em 2 para clareza
        weights = [w0, w1]

        # 1. Calcular Risco (w^T * Sigma * w)
        risk = 0
        for i in range(self.n_assets):
            for j in range(self.n_assets):
                risk += weights[i] * weights[j] * self.cov[i][j]

        # 2. Calcular Retorno (w^T * r)
        total_return = sum([weights[i] * self.returns[i] for i in range(self.n_assets)])

        # Custo Total (Hamiltoniano): Queremos minimizar Risco e Maximizar Retorno
        # H = lambda * Risco - Retorno
        cost = (self.risk_lambda * risk) - total_return
        return cost, weights

    def run_vqe(self, iterations=100):        """
        O Loop VQE:
        1. Prepara o estado (Escolhe um theta inicial)
        2. Mede a energia (Calcula o custo)
        3. Otimiza (Usa gradiente descendente para atualizar theta)
        """
        print("\n⚙️ Executando Loop Variacional...")
        print(f"{'Iter':<6} | {'Custo (Energia)':<15} | {'Theta (Radianos)':<15}")
        print("-" * 50)

        # Theta inicial aleatório
        theta = random.uniform(0, math.pi)
        learning_rate = 0.05
        
        best_theta = theta
        min_cost = float('inf')

        for i in range(iterations):
            # Calcular gradiente numérico (Diferença finita)
            eps = 0.001
            cost_current, _ = self.calculate_hamiltonian_cost(theta)
            cost_plus, _ = self.calculate_hamiltonian_cost(theta + eps)
            
            gradient = (cost_plus - cost_current) / eps
            
            # Atualizar parâmetro (Otimizador Clássico)
            theta = theta - learning_rate * gradient
            
            current_cost, current_weights = self.calculate_hamiltonian_cost(theta)

            if current_cost < min_cost:
                min_cost = current_cost
                best_theta = theta

            # Imprimir progresso a cada 20 passos para não travar o console
            if i % 20 == 0 or i == iterations - 1:
                print(f"{i:<6} | {current_cost:<15.4f} | {theta:<15.4f}")

        return min_cost, self.calculate_hamiltonian_cost(best_theta)

# ==========================================
# MAIN EXECUTION
# ==========================================
if __name__ == "__main__":
    # Dados Fictícios (Retorno Anualizado e Matriz de Covariância)
    # Ativo 0: Bitcoin (Alto Retorno, Alto Risco)
    # Ativo 1: Ethereum (Médio Retorno, Médio Risco)
    
    # Retornos Esperados
    EXPECTED_RETURNS = [0.15, 0.10] # 15% e 10%    
    # Matriz de Covariância (Risco e Correlação)
    # [[Var(BTC), Cov(BTC,ETH)], [Cov(ETH,BTC), Var(ETH)]]
    COVARIANCE_MATRIX = [
        [0.04, 0.02], # BTC é volátil (0.04)
        [0.02, 0.02]  # ETH é menos volátil, mas correlacionada
    ]
    
    ASSETS = ["Bitcoin", "Ethereum"]

    # Instanciar o Otimizador
    vqe = VQEOptimizer(ASSETS, EXPECTED_RETURNS, COVARIANCE_MATRIX)

    # Rodar o algoritmo
    final_cost, result_weights = vqe.run_vqe()

    # Mostrar Resultado Final
    print("\n" + "="*50)
    print("🏆 RESULTADO FINAL DA OTIMIZAÇÃO QUÂNTICA")
    print("="*50)
    
    print(f"📉 Menor Custo (Energia): {final_cost:.4f}")
    print("\n💰 Alocação Sugerida:")
    for i, asset in enumerate(ASSETS):
        # Converter pesos para porcentagem
        percent = result_weights[i] * 100
        print(f"   -> {asset}: {percent:.1f}%")
    
    print("\n✨ Algoritmo concluído. Otimização baseada em risco e retorno."
