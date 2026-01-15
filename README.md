# AUTOMAÇÃO: ENVIO DE CURRÍCULOS PELO E-MAIL
- Projeto de automação desenvolvido em Python com o objetivo de facilitar o envio de currículos por e-mail, utilizando automação de teclado e mouse para interagir com o Gmail via navegador.

## TECNOLOGIAS UTILIZADAS
- Pyhton 3
- PyautoGUI
- Time


## FUNCIONALIDADES
- Recebe o e-mail o e-mail do distinatário via input()
- Receber o nome da vaga desejada
- Abre automaticamente o Google Chrome
- Acessa o Gmail (necessário já estar logado)
- Cria um novo e-mail
- Preenche destinatário, assunto e corpo da mensagem 
- Anexa currículo automaticamente
- Envia o e-mail

## CONCEITOS E APRENDIZADOS
- Automação de tarefas repetitivas em Python 
- Uso da biblioteca PyautoGUI para controle de teclado e mouse
- Controle de tempo e execução com time.sleep() para se adeguar a velocidade da internet
- Uso de raw string (r"") para evitar erros em caminhos de arquivos no Windows
- Importância de sincronizar automação com o carregamento das páginas

## OBSERVAÇÕES IMPORTANTES
- O Gmail precisa estar logado previamente
- As coordenadas de clique (x,y) podem variar de acordo com a resolução da tela, escala do Windows e layout do navegador
- Pode ser que seja necessário o ajustar os valores de time.sleep()


## AUTOR
Ivan de Cerqueira Nunes
ivannunescn800@gmail.com