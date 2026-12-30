# Cálculo Numérico — Engenharia de Computação (IFF)

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=flat&logo=python&logoColor=white)
![Instituição](https://img.shields.io/badge/IFF-Campus%20Bom%20Jesus-008000?style=flat)
![Licença](https://img.shields.io/badge/Licen%C3%A7a-MIT-blue?style=flat)

Repositório com os algoritmos e implementações em **Python** desenvolvidos durante a disciplina de **Cálculo Numérico** do curso de **Engenharia de Computação** no **Instituto Federal Fluminense (IFF) — Campus Bom Jesus do Itabapoana**.

- **Autor:** Carlos Henrique Brasil
- **Orientação:** Prof. Rodrigo Lacerda
- **Curso:** Bacharelado em Engenharia de Computação — IFF Campus Bom Jesus do Itabapoana

---

## Estrutura do Repositório

```text
├── README.md
└── Cálculo Numérico/
├── 01_sistemas_lineares/
│   ├── eliminacao_gauss_simples.py
│   ├── eliminacao_gauss_pivotacao_parcial.py
│   ├── decomposicao_lu_simples.py
│   └── decomposicao_plu.py
├── 02_interpolacao/
│   ├── polinomio_lagrange.py
│   ├── dispositivo_pratico_lagrange.py
│   ├── polinomio_newton.py
│   ├── polinomio_gregory_newton.py
│   └── polinomio_gregory_newton_truncamento.py
├── 03_ajuste_de_curvas/
│   └── ajuste_de_curvas.py
├── 04_integracao_numerica/
│   └── integracao_numerica.py
├── 05_edos/
│   └── edos.py
├── .gitignore
├── LICENSE
├── requirements.txt
```

---

## Conteúdo e Métodos Implementados

### 1. Sistemas Lineares (`01_sistemas_lineares/`)
Métodos diretos para resolução de sistemas de equações lineares do tipo $Ax = b$:

| Arquivo | Método | Descrição |
| :--- | :--- | :--- |
| `eliminacao_gauss_simples.py` | Eliminação de Gauss Simples | Escalonamento para matriz triangular superior seguido de substituição regressiva. |
| `eliminacao_gauss_pivotacao_parcial.py` | Eliminação de Gauss com Pivotação Parcial | Seleciona o maior pivô em módulo por coluna para melhorar a estabilidade numérica. |
| `decomposicao_lu_simples.py` | Decomposição LU | Fatora $A = LU$ (Doolittle) e resolve $Ly = b$ e $Ux = y$. |
| `decomposicao_plu.py` | Decomposição PLU | Fatoração $PA = LU$ com matriz de permutação $P$ via pivotação parcial. |

### 2. Interpolação Polinomial (`02_interpolacao/`)
Construção de polinômios interpoladores a partir de conjuntos discretos de pontos $(x_i, y_i)$:

| Arquivo | Método | Descrição |
| :--- | :--- | :--- |
| `polinomio_lagrange.py` | Polinômio de Lagrange | Calcula o valor interpolado $P(x_p)$ pela fórmula clássica de Lagrange. |
| `dispositivo_pratico_lagrange.py` | Dispositivo Prático de Lagrange | Exibe tabela detalhada dos termos $L_i(x_p)$ e o resultado interpolado. |
| `polinomio_newton.py` | Polinômio de Newton | Constrói e exibe a tabela de diferenças divididas para pontos arbitrários. |
| `polinomio_gregory_newton.py` | Polinômio de Gregory-Newton | Interpolação progressiva por tabela de diferenças finitas para pontos igualmente espaçados. |
| `polinomio_gregory_newton_truncamento.py` | Interpolação com Erro de Truncamento | Interpolação por diferenças divididas acompanhada da estimativa do erro de truncamento de 3ª ordem para $f(x) = e^{3x}$. |

### 3. Ajuste de Curvas (`03_ajuste_de_curvas/`)
Script interativo (`ajuste_de_curvas.py`) com visualização gráfica via `matplotlib`:
- **Regressão Linear Simples:** cálculo da reta ajustada $y = ax + b$ e gráfico de dispersão.
- **Cálculo de Desvio:** cálculo do desvio padrão dos valores de $y$ em torno da média.
- **Método dos Mínimos Quadrados:** equação da reta, soma dos quadrados dos erros, coeficiente de determinação ($R^2$) e variância residual ($\sigma^2$).

### 4. Integração Numérica (`04_integracao_numerica/`)
Script interativo (`integracao_numerica.py`) contemplando integração com funções analíticas e dados tabelados:
- **Fórmulas de Newton-Cotes** (ordens 1 a 4).
- **Regra do Trapézio Composta** (função e tabela).
- **Regra de 1/3 de Simpson** simples e composta (função e tabela).
- **Regra de 3/8 de Simpson Composta** (função e tabela).
- **Cálculo do Erro de Truncamento** comparando o resultado numérico com o valor exato.
- **Integração Simbólica (Analítica)** utilizando `sympy`.

### 5. Equações Diferenciais Ordinárias — EDOs (`05_edos/`)
Script interativo (`edos.py`) para resolução simbólica e numérica de EDOs:
- **Resolução Simbólica** de EDOs de 1ª a 4ª ordem com `sympy`.
- **Métodos de Runge-Kutta** de 1ª ordem (Euler), 2ª ordem (Euler Modificado), 3ª ordem e 4ª ordem.
- **Comparação com a Solução Exata:** cálculo do erro absoluto em pontos escolhidos e gráfico comparativo entre as curvas aproximada e exata.

---

## Pré-requisitos e Instalação

1. Certifique-se de ter o **Python 3.8+** instalado.
2. Clone o repositório:

```bash
git clone https://github.com/<seu-usuario>/<nome-do-repositorio>.git
cd <nome-do-repositorio>
```

3. *(Opcional, mas recomendado)* Crie e ative um ambiente virtual:

```bash
python -m venv .venv
# Windows (PowerShell)
.venv\Scripts\Activate.ps1
# Linux / macOS
source .venv/bin/activate
```

4. Instale as dependências necessárias:

```bash
pip install -r requirements.txt
```

> **Observação:** os módulos `01_sistemas_lineares` e `02_interpolacao` utilizam apenas a biblioteca padrão do Python e não exigem pacotes externos.

---

## Como Executar

Execute qualquer script diretamente pelo terminal, informando o caminho relativo a partir da raiz do repositório. Exemplos:

```bash
python 01_sistemas_lineares/eliminacao_gauss_pivotacao_parcial.py
python 02_interpolacao/polinomio_newton.py
python 03_ajuste_de_curvas/ajuste_de_curvas.py
python 04_integracao_numerica/integracao_numerica.py
python 05_edos/edos.py
```

---

## Licença

Este projeto está licenciado sob a licença **MIT**. Consulte o arquivo [LICENSE](LICENSE) para mais detalhes.
