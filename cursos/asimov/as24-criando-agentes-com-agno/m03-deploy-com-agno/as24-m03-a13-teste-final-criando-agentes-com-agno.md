---
tipo: material
curso: "Engenheiro de Agentes de IA"
disciplina: "Criando Agentes com Agno"
modulo: "Deploy com Agno"
aula: 13
titulo: "Teste Final – Criando Agentes com Agno"
duracao: ""
status: material
conteudo_id: 80218
video_id: ""
temas: []
---

# Teste Final – Criando Agentes com Agno

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Criando Agentes com Agno](../as24-criando-agentes-com-agno.md) › [Deploy com Agno](as24-m03-deploy-com-agno.md)

← [Quiz 3 – Deploy com Agno](../m03-deploy-com-agno/as24-m03-a12-quiz-3-deploy-com-agno.md)

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Como uma LLM consegue “executar” tarefas no mundo real, como consultar a previsão do tempo ou enviar um e-mail?**

- O modelo possui braços robóticos virtuais que clicam na tela do computador.
- O modelo de linguagem não executa nada; ele solicita a execução através de mensagens padronizadas (Function Calling) que o framework processa.
- A LLM executa comandos diretamente no sistema operacional sem intermediários.
- A LLM armazena todo o código da internet em sua memória e o executa localmente.

**2. Qual é a principal vantagem do Agno em relação ao LangChain?**

- O Agno permite maior customização de baixo nível para especialistas.
- O Agno é o único framework que aceita modelos da OpenAI.
- O Agno não exige conhecimento prévio de Python.
- O Agno entrega muitas ferramentas prontas, permitindo construir agentes com menos código e maior velocidade de desenvolvimento.

**3. O que caracteriza a técnica de RAG (Knowledge)?**

- É a técnica de retreinar o modelo de linguagem (Fine-Tuning) do zero.
- É o uso de documentos externos (como PDFs ou sites) como base de dados para que o agente forneça respostas precisas e fundamentadas.
- É um sistema que impede o agente de usar ferramentas externas.
- É a tradução automática de prompts do português para o inglês.

**4. O que define fundamentalmente um Agente de IA?**

- É qualquer programa escrito em Python que utiliza uma chave de API.
- É um modelo de linguagem que só consegue gerar textos e e-mails de forma estática.
- É uma Large Language Model (LLM) equipada com ferramentas e operando dentro de um loop.
- É um banco de dados relacional que armazena conversas de usuários.

**5. Sobre o desenvolvimento de APIs com FastAPI para agentes, qual é a diferença básica entre os métodos GET e POST?**

- O GET é usado para enviar grandes volumes de dados confidenciais, enquanto o POST serve apenas para ler páginas.
- Não há diferença; ambos funcionam da mesma forma no navegador.
- O POST é o único método que o Agno aceita para rodar agentes localmente.
- O GET solicita dados do servidor (leitura), enquanto o POST é geralmente usado para enviar informações que podem modificar o estado do servidor

**6. Ao criar um Sistema Multi-agente no Agno utilizando “Teams”, qual é a função do “Orquestrador”?**

- Ele atua como um coordenador que pensa nas tarefas e delega qual agente especializado deve executá-las.
- Ele é um banco de dados vetorial que armazena os membros do time.
- Ele serve para limitar o uso de tokens do modelo de linguagem.
- Ele é responsável apenas por formatar as respostas em tabelas.

**7. Para que um agente do Agno utilize uma função Python customizada como ferramenta, o que é indispensável incluir no código da função?**

- Uma senha de administrador do sistema.
- Uma documentação clara (docstring) explicando o que a função faz e quais são seus argumentos.
- Um comando para deletar o histórico de mensagens.
- O uso obrigatório de modelos pagos da Anthropic.

**8. Por que é recomendado o uso do gerenciador de pacotes “uv” em vez do “pip” tradicional?**

- Porque o “uv” é o único que funciona com o framework Agno.
- Porque o “uv” é extremamente eficiente e muito mais rápido que o pip ou poetry, chegando a ser até 100 vezes mais veloz
- Porque o “uv” gera chaves de API gratuitamente para o usuário.
- Porque o “uv” transforma automaticamente arquivos de texto em agentes.

**9. Qual é o objetivo de realizar o “Deploy” de um agente em plataformas como o Render?**

- Tornar o projeto uma solução real e acessível para outras pessoas através de um endereço público na web.
- Esconder o código para que ninguém consiga utilizá-lo.
- Transformar o código Python em um arquivo executável para Windows.
- Aumentar o custo do projeto para fins de faturamento empresarial.

**10. No Agno, qual é a função do módulo de “Storage” (armazenamento)?**

- Persistir as sessões e o histórico de conversas em um banco de dados para que o agente não tenha “amnésia” ao reiniciar.
- Converter arquivos PDF em vetores matemáticos para busca.
- Aumentar a velocidade de processamento da GPU do computador.
- Criar interfaces visuais automaticamente para o usuário final.

---

← [Quiz 3 – Deploy com Agno](../m03-deploy-com-agno/as24-m03-a12-quiz-3-deploy-com-agno.md)
