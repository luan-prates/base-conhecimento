---
tipo: aula
curso: "Analista de Dados"
disciplina: "Lendo e Escrevendo Arquivos"
modulo: "Lendo diferentes tipos de arquivos"
aula: 3
titulo: "Lendo e Escrevendo Planilhas"
duracao: "16:49"
status: transcrita
conteudo_id: 1226
video_id: "014334a7-e954-468b-bc9d-1e2bbd31f04e"
temas: []
---

# Lendo e Escrevendo Planilhas

[Analista de Dados](../../00-analista-de-dados.md) › [Lendo e Escrevendo Arquivos](../da34-lendo-e-escrevendo-arquivos.md) › [Lendo diferentes tipos de arquivos](da34-m03-lendo-diferentes-tipos-de-arquivos.md)

← [DESAFIO – Modificando arquivo html](../m03-lendo-diferentes-tipos-de-arquivos/da34-m03-a02-desafio-modificando-arquivo-html.md) · [DESAFIO – Separando e Consolidando Planilhas](../m03-lendo-diferentes-tipos-de-arquivos/da34-m03-a04-desafio-separando-e-consolidando-planilhas.md) →

Material: <https://drive.google.com/file/d/1QCGhG2lBlWlHTtpLn3w_qhp5nNmO6arc/view?usp=sharing>

## Transcrição

**[00:00]** Bem-vindos a mais uma aula, meus caros, e nessa aula a gente vai começar a tratar com dados de planilhas, como a gente lê e como a gente escreve aqueles arquivos xlsx, os famosos arquivos de Excel. Então vamos lá. Para trabalharmos com arquivos de planilhas, tem uma biblioteca que é essencial para todo programador Python, chamada pandas. Vocês já devem ter conhecido, já devem ter ouvido falar, talvez já mexeram um pouco com elas. E é ela que a gente vai utilizar neste curso. Ela é uma biblioteca de terceiro, não é uma biblioteca padrão de Python, portanto a gente tem que instalá-la através de pip. Então, pip install pandas, no caso aqui a gente já tem o pandas instalado, e outra biblioteca que a gente vai ter que instalar para conseguir ler as planilhas.

**[00:58]** pip install openpxel A gente já tem essas instaladas, vou deixar aqui nos comentários os pip install para vocês não esquecerem. Certo, gente? Então vamos começar importando o pandas. Ah, antes disso, quero mostrar os dados que a gente vai estar tratando nessa aula. Aqui a gente tem uma planilha de clientes, vou abrir essa planilha. Então está aqui a planilha, e vocês podem ver que tem o nome dos clientes, telefone, e-mail e receita.

**[01:47]** Obviamente são todos dados fictícios, esses dados inclusive foram criados por este script aqui, criar lista clientes. Se vocês quiserem dar uma olhada no script, fique à vontade, mas não há necessidade. Então tem o nome dos clientes, tem os telefones, tem os e-mails, receita. Podem ver que está separado por abas diferentes, cada aba referente a um estado diferente. Rio Grande do Sul, Santa Catarina, Paraná, São Paulo. Perfeito? Esses são os dados que a gente vai tratar hoje. Primeiro, vamos importar o nosso pathlib. E vamos importar pandas. Em geral se importa pandas como pd.

**[02:43]** Da seguinte forma. É uma convenção, os programadores de Python utilizam assim e sempre utilizam pd para se referenciar a pandas, que é uma biblioteca muito utilizada. Como é que a gente faz para ler então? Primeira coisa, classe atual, nunca vamos esquecer disso. Vamos pegar então o nosso arquivo tabela clientes.pd.read Lembrando que read em inglês significa ler, então é ler Excel.

**[03:42]** Agora a gente vai pegar dentro da pasta atual, está dentro de planilhas, barra clientes.xlsx Vamos ler ou pintar? O método read, porque quando a gente lê esse Excel ele vai retornar um objeto de data frame, que é uma classe do pandas para tratamento de tabelas. Então quando a gente utiliza o método read do pandas, a gente pode colocar um argumento 10 por exemplo, ele vai nos mostrar os 10 primeiros elementos dessa tabela.

**[04:28]** E está aqui, os 10 primeiros itens da tabela. Show de bola. Então agora, qual das abas a gente leu? Foi a RS? Deixa eu abrir de novo aqui até para vocês lembrarem. Tela aberta. Vocês podem ver que foi a RS. Patricia, Heather, Eleanor, Louise, Rivers. Patricia, Heather, Eleanor, Louise. Foi a RS, leu então a primeira aba. Mas como é que eu faço para ler outras abas? Então eu vou mostrar aqui para vocês. Vou comentar essa parte aqui. Eu posso usar o argumento.

**[05:23]** Ship name. Digamos que eu quero a Santa Catarina. Não, não. David, Josie, Jules, Dani, Isabela. Vamos ver se é isso mesmo. Poxa, eu fechei de novo a panilha. Está aqui. Santa Catarina. David, Josie, Dani, Isabela. Está certo. Então conseguimos ler outras abas. Perfeito. Outra coisa que a gente pode fazer. Digamos que a gente não quer que o header, ou seja, a parte inicial aqui da tabela, seja a primeira linha.

**[06:11]** Seja a segunda. Então a gente pode colocar header1. A gente estava aprintando esse aqui ainda. E vocês podem ver que sumiu aquele cliente, esse telefone, e ficou como header o nome da primeira pessoa. Obviamente agora isso aqui não nos é interessante. Então a gente mantém o header como zero, que é o padrão do método. Perfeito? Nome, telefone, e-mail, receita. A gente pode também, como vocês podem ver, o DataFrame está nos mostrando aqui o 0, 1, 2, 3, 4. Isso aqui é o índice do DataFrame, é como a gente se guia dentro dele. A gente pode querer que a primeira linha, por exemplo, de nome, se torne o índice e o que vai fazer com que suma é essa linha aqui com números.

**[07:03]** Como é que a gente faz isso? A gente faz o indexCol igual a zero. Deixa eu copiar aqui, para manter a ordem. Então a gente faz o indexCol. E agora vocês podem ver que sumiu os númerozinhos e o índice desse DataFrame se tornou os nomes. Fácil assim. Outra coisa importante. Caso a gente não queira importar todas as colunas do DataFrame.

**[07:49]** Digamos que a gente tem um DataFrame muito grande, que tem 300 colunas, mas a gente está preocupado em uma, duas, três colunas daquela tabela. Então a gente pode utilizar o useCols. E aqui eu vou usar A, eu quero coluna A até B. Da mesma forma que a gente utiliza em Excel. Desculpa, useCols não tem underline. Então eu só tenho a coluna A e B.

**[08:36]** Eu poderia também passar uma lista no useCols 0 e 1. O que eu peço para ele pegar a coluna 0. Lembre-se que sempre em computação o número 0 representa a primeira linha, o primeiro item. O número 1 representa o segundo e assim por diante. Então aqui a gente está pegando as colunas 0 e 1, ou seja, a primeira e a segunda. Outra coisa importante. Nesse caso a gente tem os valores numéricos, e pode ver que eles estão separados por ponto. Caso a gente queira garantir que quando a gente transfira esses dados para dentro do Python, para dentro do nosso script, ele saiba que ponto significa uma decimal, ou seja, para quebrar, fazer o vírgula alguma coisa, representa-se a decimal.

**[09:27]** Então a gente tem que deixar isso explicitamente para o Python para garantir que não haja erros. Então a gente vai fazer... Muitas das vezes ele acerta, a gente não precisa, mas é bom garantir que não vai ter erro. Então a gente fala que o decimal, no caso dos nossos dados, é representado por ponto. Assim. Interpretado por pontos. Aqui não vai ter diferença, acho que já tinha interpretado da forma certa. E também, às vezes a gente tem números, isso é muito comum no padrão americano, onde tem uma quebra nos milhares com pontos. Então, às vezes você tem essa quebra de milhares por pontos.

**[10:18]** Quando os nossos números tem essa quebra de milhares, a gente pode também avisar para o Python que está tendo uma quebra de milhares. De que forma a gente mostra para o Python que existe essa quebra de milhares, é com o parâmetro thousands. Então, a gente está avisando que quando eu tiver uma quebra de milhares, ela vai ser com ponto. No nosso caso, eu acredito que não vai dar influência nenhuma. Olha, na verdade influenciou. Ele achou que agora aqueles pontos que a gente tinha nos dados eram quebras de milhares e modificou o nosso dado.

**[11:13]** Ou seja, a gente está informando coisas erradas. Mas isso aqui também é para vocês saberem, não é para converter esses dados que a gente tem. Porque os dados originais, lembrem, eram assim. E agora ele está achando que isso aqui é uma quebra de milhares e está convertendo os dados de forma errada. De novo, é só para vocês saberem. Agora pessoal, como é que a gente escreve uma planilha? É bem simples também utilizando o pandas. Primeiro a gente vai ler a nossa tabela de clientes. Vou pegar aqui o que a gente acabou de ler. Estou lendo a minha tabela de clientes. E essa própria tabela, que na verdade é um objeto de DataFrame, eu posso dar um ponto to para.

**[12:03]** To em inglês é para Excel. Agora eu vou dizer que eu quero colocar isso em um cópia clientes. Simples assim. Podem ver que surgiu o cópia clientes. Tá certo gente? Mas lembrando, a gente pode até abrir o cópia clientes. Deixa eu abrir aqui. Olha, ele ficou formatado diferente, isso aqui não nos importa, mas o que nos importa é que ele fez apenas a primeira tabela. A primeira tabela de clientes do Rio Grande do Sul, no caso. E não fez as outras.

**[12:51]** E aí, como é que a gente faz para fazer todas? Então, é isso que a gente vai tentar resolver agora. A gente vai tentar escrever diversas abas diferentes. Então, a gente vai, da mesma forma que a gente fez anteriormente, a gente vai ler primeiro os clientes do Rio Grande do Sul. Vou chamar isso aqui de XRS. Depois os de Santa Catarina.

**[13:38]** SC. E para escrever em diversas abas de uma vez só, a gente tem que criar um objeto especial do Pandas. Vou mostrar para vocês como é que se faz. With pd.excelwriter. Vou colocar aqui, vou subscrever. Vou até apagar ela, na verdade. As nova família.

**[14:28]** Eu vou pegar a primeira tabela de clientes do Rio Grande do Sul. Vou dar aqui no Excel, que vocês já conhecem. A primeira coisa que eu tenho que fazer é adicionar esse writer, esse escrevedor. E eu vou passar o nome da aba que eu quero. Aba, name, nome. Aqui, como é o XRS, eu vou escrever RS. Aqui, Santa Catarina. Vamos rodar, vamos ver o que vai dar.

**[15:15]** Girou a cópia de clientes, vamos ver como é que está esta cópia de clientes. Vamos ver se girou certinho. Aqui. E ó, temos Rio Grande do Sul, Santa Catarina. Tá? Bem simples. E a última coisa que eu quero mostrar para vocês. Vocês viram nessa cópia de clientes que está ficando com aquela índice feio, né? Esse índice aqui eu vou mostrar de novo para vocês. A gente não quer mais isso aqui, tá? Como é que a gente faz então? A gente coloca. Index igual a falso. Tá?

**[16:01]** Vou apagar aqui o cópia de clientes anterior. Com certeza. Vamos rodar. Girou o cópia de clientes novo. Vocês podem ver agora que está sem aquele índice feio. Tá bom, gente? Então era isso por essa aula. Espero que vocês já tenham entendido como é que se usa esses arquivos de tabela. Como é que a gente escreve eles. Os arquivos Excel. A manipulação deles não faz parte do escopo desse curso. Mas a gente tem diversos cursos aqui dentro da nossa plataforma. Que tratam sobre isso. Então se você quiser manipular esses dados. Retirar dados, procurar dados dentro dessas tabelas. A gente tem outros cursos para isso. Espero que vocês tenham gostado. E nos vemos na próxima aula.

---

← [DESAFIO – Modificando arquivo html](../m03-lendo-diferentes-tipos-de-arquivos/da34-m03-a02-desafio-modificando-arquivo-html.md) · [DESAFIO – Separando e Consolidando Planilhas](../m03-lendo-diferentes-tipos-de-arquivos/da34-m03-a04-desafio-separando-e-consolidando-planilhas.md) →
