#!/usr/bin/env python3
"""
Script para criar a estrutura completa do repositório de exercícios.
Execute uma vez para montar todas as pastas e READMEs iniciais.
"""

import os

estrutura = {
    "python": {
        "desc": "Exercícios de Python — do básico ao avançado",
        "pastas": ["01_basics", "02_oop", "03_functional", "04_advanced"]
    },
    "sql": {
        "desc": "Exercícios de SQL — consultas, joins, funções de janela",
        "pastas": ["01_select_basics", "02_joins", "03_aggregations", "04_subqueries", "05_window_functions"]
    },
    "data_analysis": {
        "desc": "Análise de dados com NumPy, Pandas, Matplotlib e Seaborn",
        "pastas": ["01_numpy", "02_pandas", "03_matplotlib", "04_seaborn"]
    },
    "machine_learning": {
        "desc": "Machine Learning com Scikit-learn",
        "pastas": ["01_supervised", "02_unsupervised", "03_evaluation", "04_feature_engineering"]
    },
    "deep_learning": {
        "desc": "Deep Learning com PyTorch",
        "pastas": ["01_neural_networks", "02_cnn", "03_rnn", "04_transformers"]
    },
    "math": {
        "desc": "Matemática aplicada — álgebra linear, cálculo, estatística",
        "pastas": ["01_linear_algebra", "02_calculus", "03_statistics", "04_probability"]
    },
    "algorithms": {
        "desc": "Algoritmos e estruturas de dados",
        "pastas": ["01_sorting", "02_searching", "03_data_structures"]
    }
}

def criar_readme_area(area, desc, pastas):
    return f"""# {area.replace('_', ' ').title()}

> {desc}

## Subáreas

{chr(10).join(f'- `{p}/`' for p in pastas)}

## Níveis
- 🟢 easy — Iniciante
- 🟡 medium — Intermediário  
- 🔴 hard — Avançado
- ⚫ expert — Expert
"""

def criar_readme_subpasta(area, subpasta):
    return f"""# {subpasta.replace('_', ' ').replace('-', ' ').title()}

**Área:** {area.replace('_', ' ').title()}  
**Subárea:** {subpasta}

## Exercícios

| # | Título | Nível | Status |
|---|--------|-------|--------|
| - | - | - | - |

> Exercícios serão adicionados progressivamente.
"""

def criar_gitkeep(path):
    with open(os.path.join(path, ".gitkeep"), "w") as f:
        pass

base = "exercises"
os.makedirs(base, exist_ok=True)

for area, info in estrutura.items():
    area_path = os.path.join(base, area)
    os.makedirs(area_path, exist_ok=True)
    
    # README da área
    with open(os.path.join(area_path, "README.md"), "w", encoding="utf-8") as f:
        f.write(criar_readme_area(area, info["desc"], info["pastas"]))
    
    # Subpastas
    for subpasta in info["pastas"]:
        sub_path = os.path.join(area_path, subpasta)
        os.makedirs(sub_path, exist_ok=True)
        
        with open(os.path.join(sub_path, "README.md"), "w", encoding="utf-8") as f:
            f.write(criar_readme_subpasta(area, subpasta))
        
        criar_gitkeep(sub_path)

print("✅ Estrutura criada com sucesso!")
print(f"📁 Pasta base: {os.path.abspath(base)}")
