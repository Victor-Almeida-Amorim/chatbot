import gspread

def criar_linha(numero_paciente, dias):
    try:
        gc = gspread.service_account(filename='key.json')

        spreadsheet = gc.open("Chatbot contexto")
        
        worksheet = spreadsheet.worksheet("Chatbot")

        nova_linha = [numero_paciente, 0, dias]
        
        worksheet.append_row(nova_linha)
        
        print(f"Linha para o número {numero_paciente} criada com sucesso na planilha.")
        return True, "Linha criada com sucesso"

    except gspread.exceptions.SpreadsheetNotFound:
        print("Erro: A planilha ou a aba 'Chatbot' não foi encontrada.")
        return False, "Planilha não encontrada"
    except Exception as e:
        print(f"Ocorreu um erro inesperado ao acessar o Google Sheets: {e}")
        return False, str(e)

def deletar_linha(numero_paciente):
    try:
        gc = gspread.service_account(filename='key.json')

        spreadsheet = gc.open("Chatbot contexto")

        worksheet = spreadsheet.worksheet("Chatbot")

        if verificar_linha(numero_paciente):
            cell = worksheet.find(str(numero_paciente), in_column=1)
            worksheet.delete_rows(cell.row)
            print(f"Linha para o número {numero_paciente} (linha {cell.row}) deletada com sucesso.")
            return True, f"Linha {cell.row} deletada"
        else:
            print(f"Número {numero_paciente} não encontrado na planilha. Nenhuma linha foi deletada.")
            return False, "Número não encontrado"

    except gspread.exceptions.SpreadsheetNotFound:
        print("Erro: A planilha ou a aba 'Chatbot' não foi encontrada.")
        return False, "Planilha não encontrada"
    except Exception as e:
        print(f"Ocorreu um erro inesperado ao acessar o Google Sheets: {e}")
        return False, str(e)

def verificar_linha(numero_paciente):
    try:
        gc = gspread.service_account(filename='key.json')

        spreadsheet = gc.open("Chatbot contexto")

        worksheet = spreadsheet.worksheet("Chatbot")

        cell = worksheet.find(str(numero_paciente), in_column=1)

        if cell:
            print(f"Número {numero_paciente} encontrado na planilha.")
            return True
        else:
            print(f"Número {numero_paciente} não encontrado na planilha.")
            return False

    except gspread.exceptions.SpreadsheetNotFound:
        print("Erro: A planilha ou a aba 'Chatbot' não foi encontrada.")
        return False, "Planilha não encontrada"
    except Exception as e:
        print(f"Ocorreu um erro inesperado ao acessar o Google Sheets: {e}")
        return False, str(e)