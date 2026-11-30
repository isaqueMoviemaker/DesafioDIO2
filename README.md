Desafio DIO -  Vscode- Python E Keylogger

Projeto desenvolvido para o Bootcamp de Cibersegurança da DIO. O objetivo foi criar um script que captura teclas e envia relatórios automáticos, focando em técnicas de automação e segurança básica.

Como funciona o código
 Entender isso deu trabalho e acho que a lógica nao é simples e direta como dizem:
 Captura:A biblioteca `pynput` "escuta" o teclado e guarda tudo em uma memória temporária.
 Segurança:As credenciais do e-mail não ficam expostas no código. Elas são lidas de um arquivo `.env` (oculto) usando a lib `python-dotenv`.
 Envio Automático: Um Timer roda em paralelo e, a cada 60 segundos, conecta ao servidor do Gmail e despacha o log capturado.
 Stealth:** O script pode ser executado como `.pyw` para rodar em segundo plano, sem janelas.

O que eu entendi (que sou burro pra caramba)
 Como manipular entradas de teclado (I/O) com Python.
 A importância de (não hardcodar que é o mesmo que codificação rígida) e usar Variáveis de Ambiente (`.env`) para segurança.
 Automação de tarefas e envio de e-mails via protocolo SMTP.
 Diferença de execução entre processos de console e processos de background no Windows.

Este projeto tem fins estritamente educacionais.