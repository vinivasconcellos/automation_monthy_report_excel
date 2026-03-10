import pandas as pd
import os
import sys
from pathlib import Path
# adiciona src ao path
sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))
from gerar_relatorio_mensal import gerar_relatorios_mensais

BASE_DIR = Path(__file__).resolve().parents[1]
arquivo = BASE_DIR / "data" / "postagens_categorizadas_2025.xlsx"
df_postagens2025 = pd.read_excel(arquivo)

# gerar relatórios mensais em excel
gerar_relatorios_mensais(df_postagens2025)