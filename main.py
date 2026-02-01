import csv

def clean_data(row):
    """
    Data Cleaning Universal: Limpa strings e trata nulos 
    sem precisar saber o nome das colunas.
    """
    return {
        key: (value.strip().title() if isinstance(value, str) and value.strip() else (value if value else "Não Informado"))
        for key, value in row.items()
    }

def process_automation(input_file, output_file):
    print(f"\n🔍 Analisando: {input_file}...")
    
    try:
        with open(input_file, mode='r', encoding='utf-8') as infile:
            reader = csv.DictReader(infile)
            final_data = []
            
            for row in reader:
                # Lógica Condicional Automática:
                # Tenta converter cada valor para número se ele parecer um número
                for key, value in row.items():
                    if isinstance(value, str) and value.replace('.', '', 1).isdigit():
                        try:
                            row[key] = float(value) if '.' in value else int(value)
                        except ValueError:
                            pass
                
                final_data.append(clean_data(row))

        if final_data:
            with open(output_file, mode='w', newline='', encoding='utf-8') as outfile:
                writer = csv.DictWriter(outfile, fieldnames=final_data[0].keys())
                writer.writeheader()
                writer.writerows(final_data)
                
            print(f"✅ Sucesso! Gerado: {output_file}")

    except Exception as e:
        print(f"⚠️ Erro ao processar: {e}")

if __name__ == "__main__":
    # Agora o script pergunta qual arquivo você quer limpar
    arquivo = input("📄 Digite o nome do arquivo CSV (ex: netflix_titles.csv): ")
    saida = f"limpo_{arquivo}"
    process_automation(arquivo, saida)