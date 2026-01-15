"""Automação par facilitar o envio de currículos pelo e-mail"""

import pyautogui #biblioteca para automação
import time #biblioteca para adicionar tempo



#Comandos pyautogui
#pyautogui.write --> escrever um texto
#pyautogui.press --> aperta uma tecla do teclado
#pyautogui.hotkey --> aperta um atalho (hotkey)

#Variáveis 
link = "https://mail.google.com/mail/u/0/#inbox" #Variável com link de acesso que vai ser escrito no Chrome
email = input("Informe o e-mail que deseja enviar: ") #e-mail que vai ser enviado o currículo
vaga = input("Informe a vaga que você deseja se candidatar: ")# assunto do e-mail
curriculo = r"C:\Users\ivann\Downloads\Ivan de Cerqueira Nunes (1).pdf" #O r antes da do caminho ajuda o python a não confundir a barra \ com caracteres especiais 


#PRIMEIRO PASSO: Abrir o Chrome e acessar o Gmail

pyautogui.PAUSE = 0.5 #Informa a velocidade que os comandos vão ser executador
pyautogui.press("win") #Comando que pressiona a tecla Windows
pyautogui.write("Chrome") #Comando que escreve a palavra Chrome na barra de pesquisa do windows
time.sleep(3)#pausa de 3 segundos para que o pc pesquise o navegador e em seguida abra ele 
pyautogui.press("enter") #Presssiona a tecla enter e abre o navegador
time.sleep(12)#12 segundos para abrir o navegador
pyautogui.write(link)#escreve o link de e-mail na barra de navegação do chrome
#Obs: O email precisa já está logado
pyautogui.press("enter")#aperta enter e entra no link escrito
time.sleep(12)#tempo de 12 segundos para acessar a página
pyautogui.click(x=119, y=217) #código que realiza um click nas coordenadas informadas
time.sleep(7)#tempo de 7 segundos para carregamento da página 
pyautogui.click(x=870, y=302)
time.sleep(5)


#PRIMEIRO DOIS: Escrever o e-mail que vai ser enviado, o assunto e anexar o currículo 

pyautogui.write(email) #Escreve o email na caixa de envio
pyautogui.press("tab") #pressiona para não adicionar outro e-mail
pyautogui.press("tab") #pressiona tab para pula para o assunto
pyautogui.write(f"Currículo para a vaga {vaga}") #escreve o assunto com o valor da variável que você escreveu
pyautogui.press("tab") #pressiona tab para pula para o corpo do e-mail
pyautogui.write(f"Bom dia.\n"
               f"Segue em anexo meu curriculo para a vaga de {vaga}\n"
                "Atenciosamente, Ivan de Cerqueira Nunes." ) #Escreve o corpo do e-mail
time.sleep(5) #Tempo de 5 segundos para carregar o conteúdo escrito
pyautogui.click(x=962, y=682) #código que realiza um click nas coordenadas informadas
time.sleep(5) #Tempo de 5 segundos para carregar os arquivos e localizar o currículo
pyautogui.write(curriculo) #Escreve no pesquisar do arquivos o caminho do currículo 
pyautogui.press("enter") #pressiona enter para anexar o currículo
pyautogui.press("tab") #aperta tab para pular para o botão de enviar 
pyautogui.press("enter") #aperta enter para enviar o e-mail 

#OBS: As coordenadas de click do mouse podem váriar de Layout, telas e Windows. Assim como a função time.sleep() pode precisar ser modificada dependendo da velocidade da internet


