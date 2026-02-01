# DataCleaner Automation 🚀

Este projeto é uma ferramenta de automação desenvolvida em Python para transformar conjuntos de dados "caóticos" e despadronizados em bases estruturadas, prontas para análise em ferramentas de BI (Power BI, Tableau) ou Excel.

## 🧠 Conceitos e Competências Aplicadas

Seguindo os princípios de um script resiliente, esta automação foca em:

* **Data Cleaning:** Normalização avançada de strings (Title Case, remoção de espaços) para padronização de cadastros.
* **Lógica Condicional:** Tratamento automático de *missing values* (substituindo vazios por "Não Informado") e conversão dinâmica de tipos de dados.
* **Estruturas de Dados:** Uso intensivo de **Dictionary Comprehensions** para garantir filtragem e organização performática dos dados.
* **Persistência:** Escrita de arquivos CSV utilizando **Gerenciamento de Contexto** (`with open`), garantindo que o arquivo seja salvo corretamente mesmo em caso de erro.

## 🛠️ Funcionalidades

- **Universalidade:** O script identifica automaticamente colunas numéricas e de texto, independente do nome da coluna no CSV.
- **Interatividade:** Permite ao usuário definir o arquivo de entrada via terminal.
- **Resiliência:** Tratamento de erros para evitar interrupções por dados corrompidos ou tipos inesperados.

## 🚀 Como Executar

1. Certifique-se de ter o **Python 3.x** instalado.
2. Clone este repositório:
   ```bash
   git clone [https://github.com/seu-usuario/datacleaner.git](https://github.com/seu-usuario/datacleaner.git)