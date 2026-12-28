---
tipo: aula
curso: "Analista de Dados"
disciplina: "Análise de dados em 10 minutos com Claude Code"
modulo: "Entendendo como tudo funciona"
aula: 2
titulo: "A importância do arquivo CLAUDE.md"
duracao: "05:31"
status: transcrita
conteudo_id: 75929
video_id: "8eb7713d-055b-450b-a363-67fc5584fa10"
temas: []
---

# A importância do arquivo CLAUDE.md

[Analista de Dados](../../00-analista-de-dados.md) › [Análise de dados em 10 minutos com Claude Code](../da04-analise-de-dados-em-10-minutos-com-claude.md) › [Entendendo como tudo funciona](da04-m02-entendendo-como-tudo-funciona.md)

← [A estrutura ideal do projeto](../m02-entendendo-como-tudo-funciona/da04-m02-a01-a-estrutura-ideal-do-projeto.md) · [Skills e comandos: transformando o Claude em um analista](../m02-entendendo-como-tudo-funciona/da04-m02-a03-skills-e-comandos-transformando-o-claude-em-um.md) →

Material: <https://drive.google.com/file/d/1YAxiCA97EGnPjOj1Snh2x2CmtZBDex7a/view?usp=sharing>

## Transcrição

**[00:00]** Bom galera, e para que serve então esse arquivo aqui, o CloudMD? Por que eu deixei ele para uma aula sozinha? Porque esse arquivo aqui é muito importante no momento que a gente estiver trabalhando com o Cloud dentro de uma pasta de algum projeto. Esse arquivo aqui basicamente reúne instruções que o Cloud vai seguir obrigatoriamente. Como é que isso funciona? Se a gente abrir um terminal aqui em alguma pasta que tenha esse arquivo Cloud.md e eu acessar o Cloud aqui, vou iniciar ele aqui, eu vejo que eu conseguiria escrever qualquer mensagem aqui, mandar para ele. Então, qualquer coisa que eu mandar aqui assim, ele vai sempre buscar um arquivo CloudMD e vai inserir isso dentro do prompt dele. Então, sem que eu precise ficar repetindo as instruções, repetindo essa mesma coisa que está no CloudMD, se tiver esse arquivo dentro da pasta, ele vai sempre incluir aquilo no prompt.

**[00:47]** Ou seja, aqui eu posso botar instruções de alto nível que o Cloud tem que seguir, no caso desse projeto aqui, para conseguir fazer uma análise de dados efetiva. E esse é um dos grandes segredos para análise de dados funcionar tão bem como vocês acabaram de ver na primeira aula. Porque dentro do CloudMD, vou abrir para vocês aqui, tem diversas regrinhas muito importantes, porque muitas das coisas que eu estava falando antes sobre a gente precisa escrever blocos curtos de código, precisa ter uma pergunta clara, precisa ter uma definição embaixo do resultado que foi encontrado, está descrito aqui dentro para o Cloud consumir na hora que ele for analisar os dados. Então, vejam aqui o que está escrito. Essas são as regras de casa, valem em toda sessão. O método da análise, como conduzir, está na Skill Analista Senior. Então, eu já vou falar um pouquinho mais sobre as Skills também, mas vejam que existe uma habilidade específica do Cloud para analisar os dados.

**[01:37]** Mas isso daqui a sim é, digamos, a análise de uma forma geral, que precisa ser conduzido, de que forma, com que ferramentas. Então, tem uma parte de ferramentas, falando para usar o JupyterMCP. Se ele não utilizar o JupyterMCP ou se a gente não tiver o JupyterMCP instalado, então o Cloud vai ter que ficar lendo o arquivo inteiro, todo esse notebook, toda vez. Ele não vai ter habilidades específicas para interagir com o Jupyter. A gente já vai falar um pouquinho mais sobre isso também quando eu falar do MCP especificamente. Aqui tem diversas regras para ele ser conciso. Então, cada célula responde uma pergunta. Isso daqui, de novo, é muito importante, senão a IA vai tentar misturar um monte de perguntas na mesma célula, a gente perde essa clareza. Células curtas, de cinco a oito linhas. A maioria das células de análise tem de uma a três linhas, os gráficos ficam em torno de cinco. Passar de dez linhas é sinal de que a célula mistura preparação com visualização de dados, é melhor separar da forma que o analista de fato faria as coisas.

**[02:29]** Sem comentários que repetem o código, então não precisa ter um comentário de calculando a média, se tem uma linha que está escrita como df.min. Min é média, eu consigo entender isso só olhando para o código, mas eu não quero que ela fique sujando todo o notebook, botando um monte de comentários que não são necessários. E se ele precisar desenvolver o raciocínio, então utiliza as células de markdown. Ou seja, voltando aqui para análise, as células de markdown são essas células aqui onde são puramente texto. Outra coisa importante, outputs inspecionáveis, então ele está sempre usando métodos como read, describe e coisas assim, porque são métodos que resumem um pouco das informações que tem naqueles dados. O ponto read, por exemplo, vai mostrar só as cinco primeiras linhas, então não preciso ver a tabela inteira que ele calculou aqui, eu só quero ter esse ponto read para conseguir ver a cara dessa tabela, ver se está mais ou menos ok, de forma que não fique um tabelão ocupando toda a parte do meu notebook também.

**[03:20]** Outra coisa muito importante, mostrou, transformou, verifique. Toda célula que modifica o data frame, que cria e altera colunas, converte tipos ou aplica um filtro, precisa ser conferido depois. Então isso é algo que um analista de dados sempre faz também. Olha só, aqui eu estou criando uma coluna de faturamento, aqui eu estou criando uma de mês, uma semana. No final dessa célula aqui, eu preciso checar para saber se essas colunas foram criadas da forma certa. Então eu estou olhando as primeiras linhas dessa tabela aqui, selecionando algumas colunas para saber que elas existem, foram criadas da forma certa, está fazendo sentido. Eu como analista de dados nunca confiaria simplesmente num método assim, porque eu preciso rodar para ver que beleza, rodou certo, está funcionando, não são valores vazios que estão aparecendo aqui. Tem um bloco aqui que é sobre linguagem, para reduzir um pouco o jargão, explicar de forma simples. Tem algumas questões aqui de formatação específicas do notebook, que eu via que o Claude às vezes tentava escrever alguma coisa e saia um pouquinho errado, então pedi para ele reformatar.

**[04:13]** Outra coisa muito importante, sempre execute as células para verificar que funcionam, não assuma que o código está correto, isso daqui acontece direto quando a gente tenta fazer análise de dados com o IA, elas vão dar um blocão de texto com o código antirroda e o código não funciona. Então aqui eu estou passando a responsabilidade de rodar e ver se rodou para o Claude, não para mim. E mais ainda, se a célula der erro, eu estou falando para ele ler o traceback, ler a mensagem de erro antes de corrigir, não ficar chutando aleatoriamente o que pode ser o erro. Se precisar instalar um pacote, ele pode instalar, e se ele notar que o notebook ficou inconsistente, algo que pode acontecer quando a gente roda uma célula aqui, roda de lado, deleta, muda, porque tem essa flexibilidade, então ele deve reiniciar o notebook, rodar tudo para ver o que está acontecendo de fato. Mas o que eu quero que fique claro aqui nessa aula é que esse arquivo do Claude MD é muito importante justamente por estabelecer todas essas regrinhas.

**[05:03]** E claro, lembrando que esse arquivo aqui nada mais é do que um arquivo de texto, então eu posso abrir em um editor de texto padrão aqui assim e sair editando o arquivo, botando qualquer regrinha a mais, qualquer coisa que eu queira botar aqui que faça sentido para a minha análise. Bom, passamos pelo arquivo Claude MD e na próxima aula eu quero mostrar para vocês as skills, as habilidades do Claude, porque nelas estão todos os detalhes de como fazer uma análise de dados, como plotar gráficos e como verificar se o trabalho foi feito da forma certa. Então até lá.

---

← [A estrutura ideal do projeto](../m02-entendendo-como-tudo-funciona/da04-m02-a01-a-estrutura-ideal-do-projeto.md) · [Skills e comandos: transformando o Claude em um analista](../m02-entendendo-como-tudo-funciona/da04-m02-a03-skills-e-comandos-transformando-o-claude-em-um.md) →
