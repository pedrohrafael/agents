#!/usr/bin/env python
import sys
import warnings
import os
from datetime import datetime

from engineering_team.crew import EngineeringTeam

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# Create output directory if it doesn't exist
os.makedirs('output', exist_ok=True)

requirements = """
Um sistema simples de gerenciamento de contas para uma plataforma de simulação de negociações.
O sistema deve permitir que usuários criem uma conta, depositem fundos e realizem saques.
O sistema deve permitir que usuários registrem a compra ou venda de ações, informando uma quantidade.
O sistema deve calcular o valor total da carteira do usuário e o lucro ou prejuízo em relação ao depósito inicial.
O sistema deve ser capaz de informar as posições (holdings) do usuário a qualquer momento.
O sistema deve ser capaz de informar o lucro ou prejuízo do usuário a qualquer momento.
O sistema deve ser capaz de listar as transações realizadas pelo usuário ao longo do tempo.
O sistema deve impedir que o usuário saque valores que deixariam o saldo negativo,
que compre mais ações do que pode pagar, ou que venda ações que não possui.
O sistema tem acesso a uma função get_share_price(symbol), que retorna o preço atual de uma ação,
e inclui uma implementação de teste que retorna preços fixos para BBAS3, BTC e XPML11.
"""

module_name = "accounts.py"
class_name = "Account"


def run():
    """
    Run the research crew.
    """
    inputs = {
        'requirements': requirements,
        'module_name': module_name,
        'class_name': class_name
    }

    # Create and run the crew
    result = EngineeringTeam().crew().kickoff(inputs=inputs)


if __name__ == "__main__":
    run()