import os

# Ativa o suporte a cores ANSI no terminal do Windows, se necessário
if os.name == 'nt':
    os.system('color')

# Banco de dados do estoque
estoque = {
    '100': {"descricao": "Placa de vídeo GTX 1660 ti", "valor": 950.00, "marca": "MVidea"},
    '200': {"descricao": "Fone Wireless", "valor": 50.00, "marca": "Sonya"},
    '300': {"descricao": "Carregador Tipo c 100 w", "valor": 100.00, "marca": "Semsunga"},
    '400': {"descricao": "Mouse Gamer RGB", "valor": 150.00, "marca": "LaserX"},
    '500': {"descricao": "Teclado Mecânico", "valor": 250.00, "marca": "KeyBlaster"},
    '600': {"descricao": "Monitor Full HD 24\"", "valor": 900.00, "marca": "VisionTech"},
    '70':  {"descricao": "Headset com microfone", "valor": 200.00, "marca": "AudioPlus"},
    '800': {"descricao": "Cadeira Gamer", "valor": 1200.00, "marca": "ComfortPlay"},
    '900': {"descricao": "SSD 1TB", "valor": 400.00, "marca": "QuickStor"}
}

# Paleta de cores ANSI
RED = '\033[31m'
GREEN = '\033[32m'
YELLOW = '\033[33m'
BLUE = '\033[34m'
CYAN = '\033[36m'
MAGENTA = '\033[35m'
RESET = '\033[0m'

def catalogo():
    print("\n" + YELLOW + "=== CATÁLOGO DE ITENS ===" + RESET)
    print(f"{'CÓD':<5} | {'DESCRIÇÃO':<28} | {'MARCA':<12} | {'VALOR':<10}")
    print(MAGENTA + '-' * 65 + RESET)
    for codigo in estoque:
        print(
            f"{CYAN}{codigo:<5}{RESET} | "
            f"{estoque[codigo]['descricao']:<28} | "
            f"{estoque[codigo]['marca']:<12} | "
            f"{GREEN}R$ {estoque[codigo]['valor']:.2f}{RESET}"
        )
    print(MAGENTA + '-' * 65 + RESET + "\n")

def obter_valor_valido(mensagem_prompt):
    """Garante que o usuário digite um valor numérico válido (aceitando float e vírgula)"""
    while True:
        valor_input = input(mensagem_prompt).strip().replace(',', '.')
        try:
            valor_float = float(valor_input)
            if valor_float < 0:
                print(RED + "O valor não pode ser negativo!" + RESET)
                continue
            return valor_float
        except ValueError:
            print(RED + "Entrada Inválida! Digite um número válido (ex: 150 ou 99.90)" + RESET)

def main():
    print(BLUE + "=========================================================" + RESET)
    print(BLUE + " Olá, seja bem-vindo à nossa loja de eletrônicos! " + RESET)
    print(BLUE + "=========================================================" + RESET)
    
    while True:
        print(YELLOW + '''MENU DE OPÇÕES:
  [1] SAIR
  [2] LISTAR ITENS
  [3] REMOVER ITEM
  [4] ALTERAR OU INSERIR ITENS''' + RESET)
        
        opcao = input('Escolha uma opção do menu: ').strip()
        
        if opcao == '1':
            print(GREEN + "\nSaindo do programa. Até logo!" + RESET)
            break
            
        elif opcao == '2':
            catalogo()
            
        elif opcao == '3':
            while True:
                print(YELLOW + "(Digite 'voltar' para cancelar)" + RESET)
                codigo = input('Qual o código do item que deseja remover? ').strip()
                
                if codigo.lower() == 'voltar':
                    break
                if not codigo.isnumeric():
                    print(RED + "Código inválido! Use apenas números." + RESET)
                    continue
                if codigo not in estoque:
                    print(RED + "Código não encontrado no estoque!" + RESET)
                    continue
                
                # Remoção confirmada
                removido = estoque.pop(codigo)
                print(GREEN + f"\nItem '{removido['descricao']}' removido com sucesso!" + RESET)
                catalogo()
                break
                
        elif opcao == '4':
            while True:
                catalogo()
                print(YELLOW + "(Digite 'voltar' para cancelar)" + RESET)
                codigo = input(CYAN + 'Qual o código do item? ' + RESET).strip()
                
                if codigo.lower() == 'voltar':
                    break
                if not codigo.isnumeric():
                    print(RED + "Código inválido! Use apenas números." + RESET)
                    continue
                
                # Se o código já existe
                if codigo in estoque:
                    pergunta = input(YELLOW + f"O código [{codigo}] já existe ({estoque[codigo]['descricao']}).\nDeseja alterá-lo? (s/n): " + RESET).strip().lower()
                    if pergunta != 's':
                        print(YELLOW + "Operação cancelada." + RESET)
                        continue
                        
                    print("\n" + CYAN + f"--- Atualizando Item [{codigo}] ---" + RESET)
                    descricao = input(CYAN + 'Nova descrição: ' + RESET).strip()
                    marca = input(CYAN + 'Nova marca: ' + RESET).strip()
                    valor = obter_valor_valido(CYAN + 'Novo valor: R$ ' + RESET)
                    
                    estoque[codigo] = {
                        'descricao': descricao if descricao else estoque[codigo]['descricao'],
                        'valor': valor,
                        'marca': marca if marca else estoque[codigo]['marca']
                    }
                    print(GREEN + "\nItem atualizado com sucesso!" + RESET)
                    catalogo()
                    break
                
                # Se o código não existe (Novo cadastro)
                else:
                    pergunta = input(YELLOW + f"Código [{codigo}] não existe.\nDeseja adicioná-lo ao catálogo? (s/n): " + RESET).strip().lower()
                    if pergunta != 's':
                        continue
                        
                    print("\n" + CYAN + f"--- Cadastrando Novo Item [{codigo}] ---" + RESET)
                    descricao = input(CYAN + 'Descrição do item: ' + RESET).strip()
                    marca = input(CYAN + 'Marca do item: ' + RESET).strip()
                    valor = obter_valor_valido(CYAN + 'Valor do item: R$ ' + RESET)
                    
                    estoque[codigo] = {
                        'descricao': descricao,
                        'valor': valor,
                        'marca': marca
                    }
                    print(GREEN + "\nItem adicionado com sucesso!" + RESET)
                    catalogo()
                    break
        else:
            print(RED + '\nOpção inválida, tente novamente!!\n' + RESET)

if __name__ == '__main__':
    main()

