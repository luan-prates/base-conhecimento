---
tipo: aula
curso: "Analista de Dados"
disciplina: "Análise de dados em 10 minutos com Claude Code"
modulo: "Entendendo como tudo funciona"
aula: 4
titulo: "Jupyter MCP: conectando o Claude ao Notebook"
duracao: "04:58"
status: transcrita
conteudo_id: 75931
video_id: "5e5c8153-c694-40c0-ac7d-686059557f4c"
temas: []
---

# Jupyter MCP: conectando o Claude ao Notebook

[Analista de Dados](../../00-analista-de-dados.md) › [Análise de dados em 10 minutos com Claude Code](../da04-analise-de-dados-em-10-minutos-com-claude.md) › [Entendendo como tudo funciona](da04-m02-entendendo-como-tudo-funciona.md)

← [Skills e comandos: transformando o Claude em um analista](../m02-entendendo-como-tudo-funciona/da04-m02-a03-skills-e-comandos-transformando-o-claude-em-um.md) · [Conectando o Claude Code ao MCP do Jupyter: como evitar o erro de timeout](../m02-entendendo-como-tudo-funciona/da04-m02-a05-conectando-o-claude-code-ao-mcp-do-jupyter-como.md) →

Material: <https://drive.google.com/file/d/1YAxiCA97EGnPjOj1Snh2x2CmtZBDex7a/view?usp=sharing>

## Transcrição

**[00:00]** Bom, galera, nessa aula aqui eu quero falar sobre o MCP do Jupyter que eu estou utilizando para fazer o Cloud Code se comunicar com o Jupyter Notebook. Em primeiro lugar, por que isso é necessário? Bom, um arquivo IPYNB, como eu comentei para vocês antes, é o arquivo do notebook. No caso do que está nessa pasta, representa esse notebook aqui atrás que a gente rodou na análise inicial. Mas o que acontece? Por debaixo dos panos, esse arquivo também é um arquivo de texto. Então, ele fica numa estrutura toda meio estranha. Ele, na verdade, é um grande arquivo JSON que tem toda uma estrutura específica. Ele realmente é quase ilegível nesse formato para humanos, mas isso aqui, através do programa do Jupyter, é traduzido no notebook que a gente vê aqui. Só que agora imaginem se o Cloud tentasse fazer qualquer alteração aqui dentro desse notebook.

**[00:46]** Cara, é um bloco gigantesco de texto aqui, nem sei quantas linhas que tem aqui, quase 1.700 linhas só com aquela informação que eu tenho lá. E aí, imaginem que eu vou passar para o Cloud, adicione uma figura nova lá na célula 18. Ele vai ter que ler esse conteúdo inteiro, entender onde está a célula 18, fazer uma alteração. Realmente, além de consumir muitos tokens, é bem complicado de entender essa estrutura. Por isso que é importante criar uma padronização de como o Cloud acessa esse arquivo, para ele não simplesmente pegar tudo aquilo lá e tentar adivinhar o que tem ali dentro, mas entender de antemão que aquilo lá é um notebook do Jupyter, que os notebooks do Jupyter estão estruturados dessa forma aqui, que ele consegue encontrar uma célula específica olhando para um parâmetro específico. E é exatamente isso que o MCP do Jupyter faz. É uma forma que o Cloud tem para conversar melhor com o notebook, de forma que ele não se perca tanto e não consuma tantos tokens.

**[01:37]** E o setup disso é incrivelmente simples. Então, na pasta raiz do projeto aqui, tem também esse outro arquivo solto aqui, um arquivo de JSON, que é .mcp.json. Como ele começa com ponto, ele também é um arquivo oculto, tá? Então, se vocês estiverem em Linux ou em Mac, se atentem a isso. Mas, essencialmente, esse arquivo aqui é o que o Cloud usa para saber que MCPs existem dentro daquele projeto específico ali, porque eu posso ter pastas diferentes com MCPs diferentes. No caso aqui, o único MCP que eu estou usando é o do Jupyter. Então, se eu abrir o arquivo aqui, vocês vão ver que é uma listinha bem curtinha, tem basicamente o MCP do Jupyter, e ele está usando também o UV, através desse comando UVX, para rodar. Então, tendo o UV instalado, vocês já vão ter isso instalado aqui também. E a configuração, gente, é ridiculamente simples, tá? Eu abri uma segunda pasta, que assim que está vazia, a única coisa que tem é esse mesmo arquivo de MCP.

**[02:27]** Eu vou abrir um terminal aqui e vou rodar o Cloud. Vejam qual é a primeira coisa que ele pergunta, Cloud. A primeira coisa que ele vai perguntar é se eu confio nessa pasta aqui, se ele faz para qualquer pasta no primeiro momento que eu abro ela. Vou dizer que sim. E a próxima pergunta que ele faz é a seguinte. Percebi que tem um MCP nesse projeto aqui, do Jupyter. Tu quer utilizar esse MCP ou não? Então, eu posso dizer sim, utilize esse MCP, e tem até algumas outras opções aqui, que eu posso usar a setinha aqui para escolher, mas eu vou usar o primeiro. Vejam que com isso o MCP já está instalado, já está funcionando. Se eu der aqui o comando barra MCP, eu consigo ver os MCPs que eu tenho aqui. Ele tem o MCP do Jupyter, diz aqui que está conectado, diz até que tem 17 ferramentas. Se eu der um outro Enter aqui, eu posso ver as ferramentas. Posso até reconectar, desabilitar, tem outras opções aqui. O Cloud tem todos esses menus dentro do próprio terminal aqui, que a gente pode ir acessando.

**[03:14]** Vamos ver que ferramentas existem. Então, ele consegue listar arquivos, listar kernels, que são versões de Python que estão rodando esse notebook do Jupyter, usar o notebook, listar notebooks, reiniciar o notebook, ler o notebook, inserir uma célula, subscrever uma célula, editar uma célula, executar, inserir, enfim, todas as ações que estão relacionadas com essa edição e execução de células dentro de um notebook. Tanto é que se a gente voltar aqui para a conversa com o Cloud, depois do setup inicial, vocês podem ver que ele está chamando diversas vezes aqui. Ele conectou com o MCP do Jupyter e depois aqui para baixo, chamou o MCP do Jupyter, chamou o MCP do Jupyter duas vezes, três vezes, mais uma vez, duas vezes, duas vezes. Ele está sempre utilizando esse MCP para fazer qualquer tipo de análise, escrever texto, executar células.

**[03:59]** Ele precisa dessa conexão, porque senão ele ficaria perdido lá tentando executar, como é que faz, como é que funciona. Dessa forma, a gente poupa tempo, garante que funciona da forma certa e também usa menos tokens em toda análise. Um pequeno ponto de atenção aqui sobre os MCPs, em alguns dos testes que eu fiz não funcionou a conexão e aí basicamente eu preciso vir aqui nesse menu dos MCPs, clicar em reconectar e aí ele reinicia aquele MCP. Então, apareceu aqui que ele reconectou com o Jupyter. De novo, como é que eu cheguei aqui? É comando barra MCP, vai listar todos os MCPs que eu tenho no projeto, no caso só tenho o do Jupyter e apareceu aqui que está conectado, então está funcionando. Para sair dessa tela eu aperto o ask, volto para o terminal padrão aqui do Cloud Code e eu passo o comando barra exit para sair de vez aqui do Cloud e eu volto para o meu terminal.

**[04:44]** Bom galera, uma última coisa antes da gente passar para os exemplos práticos, eu quero explicar para vocês melhor das dependências, o que vocês precisam ter instalado aqui no computador de vocês para isso funcionar de fato. Então, até a próxima aula onde a gente vai ver exatamente isso.

---

← [Skills e comandos: transformando o Claude em um analista](../m02-entendendo-como-tudo-funciona/da04-m02-a03-skills-e-comandos-transformando-o-claude-em-um.md) · [Conectando o Claude Code ao MCP do Jupyter: como evitar o erro de timeout](../m02-entendendo-como-tudo-funciona/da04-m02-a05-conectando-o-claude-code-ao-mcp-do-jupyter-como.md) →
