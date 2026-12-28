---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Engenharia de Prompts"
modulo: "Clareza e Especificidade"
aula: 4
titulo: "Delimitadores e Saídas Estruturadas"
duracao: "08:04"
status: transcrita
conteudo_id: 799
video_id: "8e6ce65d-2194-4822-b2f4-1a213ed0fce7"
temas: []
---

# Delimitadores e Saídas Estruturadas

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Engenharia de Prompts](../as23-engenharia-de-prompts.md) › [Clareza e Especificidade](as23-m02-clareza-e-especificidade.md)

← [Persona, Público e Exemplos](../m02-clareza-e-especificidade/as23-m02-a03-persona-publico-e-exemplos.md) · [Prompt Zero, One e Few-Shot](../m02-clareza-e-especificidade/as23-m02-a05-prompt-zero-one-e-few-shot.md) →

Material: <https://drive.google.com/drive/folders/1X_Lhn_Cbojzc2J4zeHX6f4c_QyJZEzm9?usp=sharing>

## Transcrição

**[00:00]** Bem-vindos, amigos, a mais uma aula aqui do nosso curso e vocês podem bem lembrar que nós estamos nessa saga de aumentar a clareza e especificidade dos nossos prompts conforme o nosso primeiro princípio. Nessa aula a gente vai falar um pouco sobre delimitadores e saídas estruturadas. Delimitadores, primeira coisa, o que que é? Obviamente um delimitador delimita algo e este algo é algo importante que o modelo não pode esquecer de utilizar na hora de dar sua resposta, tá? Então esse delimitador serve para separar algum trecho específico do prompt, um trecho importante, obviamente. Vamos dar um exemplo aqui. Até voltando ao nosso exemplo anterior, da aula anterior exemplos, né? Exemplos dos exemplos. Delimitado por quatro hashtags está um exemplo do meu estilo de escrito de e-mails e daí eu coloco o meu exemplo dentro deste delimitador, que é os quatro hashtags.

**[01:04]** Quando eu falo para o modelo assim, preste atenção neste delimitador, então quando chegar nesse delimitador ele vai, opa, isso aqui é importante, então vou levar em consideração. Isso é muito relevante, principalmente quando a gente escreve prompts grandes, conforme nossos prompts vão crescendo, crescendo, crescendo, tem alguns detalhes que a gente não quer que o nosso prompt esqueça, que o nosso modelo esqueça, que não leve em consideração. E daí a gente utiliza os delimitadores. Eu utilizo muitos delimitadores, são poucos os prompts que eu não utilizo. Isso, claro, não vou levar em consideração esses prompts mais de dia a dia. Aqui a gente está falando sobre engenharia de prompts, então a gente quer construir prompts de alto impacto, prompts que vão ser muito utilizados, prompts de um chatbot, prompts de um modelo que vai fazer diversas automações aqui para minha empresa, etc, etc. Daí sim eu vou começar a utilizar delimitadores, eu tenho certeza que vai ser muito importante para vocês. E a gente tem diversos tipos de delimitadores que a gente pode utilizar, quatro hashtags, quatro aspas simples, duas aspas simples, pipes, aspas duplas, duas aspas duplas, quatro aspas duplas, diversas, aí vocês escolhem à vontade. Eu, em geral, utilizo os quatro hashtags, como eu utilizei no exemplo anterior, e tem uma curiosidade que os quatro hashtags ocupam um espaço de um token para um modelo de linguagem, então isso é bom, facilita na hora do processamento das informações, porque eles sabem que é um token e que vai ser processado junto, no modelo isso facilita. Eu recomendo, podem utilizar também os quatro hashtags, se quiserem utilizar outros, fique à vontade. Às vezes a gente quer fazer um highlight, quer delimitar

**[02:46]** dois trechos, então a gente pode utilizar dois delimitadores diferentes. Outra coisa que eu quero falar sobre, saídas estruturadas. Qual o problema aqui? Quando a gente for escrever um programa, a gente vai utilizar Python, mais modelos de linguagem. Em geral, a gente vai fazer uma pergunta para o modelo, vai receber a resposta e essa resposta a gente vai processar no nosso programa. Digamos, vou fazer uma pergunta lá e depois eu quero a partir da resposta fazer tal coisa. Para que eu consiga processar essa resposta, ela tem que sempre vir do mesmo formato, ou seja, esse formato tem que estar estruturado, tem que ter uma estruturação que o meu programa depois já espere. Vou dar um exemplo aqui de não utilizando saídas estruturadas para vocês entenderem melhor qual o problema.

**[03:33]** Qual o nome das mães das seguintes pessoas? Ronaldinho Gaúcho, Neymar e Rivaldo. É muito possível que o modelo responda da seguinte forma. Mãe de Ronaldinho Gaúcho, Miguelina. Mãe de Neymar, Nadine. Mãe de Rivaldo, Ivone. Mas da mesma forma o modelo poderia responder assim, Miguelina, Nadine e Ivone, separado por vinhos. Ou ele poderia responder assim, os nomes das mães de Ronaldinho Gaúcho, Neymar e Rivaldo são Miguelina. Isso aqui eu não tenho consistência na minha saída. Uma vez sai de um jeito, outra vez sai de outro. Então eu realmente fico sem saber o que esperar. Para processar essa informação, digamos que eu estou com um script Python e estou tentando capturar o nome das mães de Ronaldinho, Neymar e Rivaldo, isso é muito difícil de fazer. Mas, claro, eu posso estruturar a saída e solicitar ao modelo que ele me dê uma saída estruturada.

**[04:23]** Uma saída que eu vá esperar, que eu vá aguardar, que eu saiba como é que ela vai ser. Então eu vou dar alguns exemplos para vocês. Qual o nome das mães das seguintes pessoas? Ronaldinho Gaúcho, Neymar e Rivaldo. Retorne as respostas apenas com os nomes separados por vírgulas. Então agora eu estou especificando como eu quero a minha saída. Perfeito, abri aqui o Playground da OpenAI, poderia fazer isso aqui também no chat de IPT e vou mandar essa mensagem que eu formulei. Qual o nome das mães das seguintes pessoas? Ronaldinho Gaúcho, Neymar e Rivaldo. Retorne a resposta apenas com os nomes completos das mães separados por vírgulas. Dá um submit. E aqui, Miguelina, Isabelita Silva, Nadine Santos, Dorinete Machado.

**[05:10]** Perfeito! Na verdade ele errou o nome daqui, eu acho que ele deu uma alucinada. Mas enfim, o que a gente está querendo dizer aqui é realmente a formatação. A formatação ele acertou, tá perfeita. Nomes separados por vírgulas e podem ver que a Miguelina é a mãe do Ronaldinho, a Nadine é a mãe do Neymar. Eu não sei porque a resposta tinha sido diferente antes sobre o Rivaldo. Então não sei se ele não alucinou aqui, mas isso não entra em acaso, tá? Então agora eu sei o que esperar, as saídas vão ser sempre separadas por vírgulas. Posso dar um split nos dados em Python e eu já vou conseguir saber o nome das três mães neste caso. Obviamente eu posso pedir saídas um pouco mais complexas, mais difíceis, mais elaboradas.

**[05:57]** Não precisa ser simplesmente saídas separadas por vírgulas. Então, por exemplo, vou trocar aqui. Retorne a resposta no formato de uma lista de Python. Miguelina, Nadine e Maria do Socorro, tudo separado por vírgulas. E exatamente um formato de lista de Python. Com colchetes, abre aspas, fecha aspas, perfeito. Então podem ver que eu posso utilizar algumas estruturações um pouco mais avançadas. Outro exemplo aqui. Vou pedir pra ele retornar no formato de um JSON. Se você não se lembra, o JSON é similar a um dicionário de Python. Esse JSON vai conter chave de nome, filho, nome, underline, filho, nome, underline, mãe.

**[06:43]** Vamos ver como ele se comporta. Nome, filho, Rolandinho Gaúcho. Nome, mãe, Miguelina. Nome, filho, Neymar. Nome, mãe, Nadine. Nome, filho, Rivaldo. Nome, mãe, Maria do Socorro de Andrade. Perfeito, devolveu conforme o formato solicitado. Outro exemplo. Poderia pedir pra ele retornar no formato de um HTML. Com as colunas nome do filho e a coluna nome da mãe. Vamos ver o que ele faz. Table, uma table de HTML. Nome, filho. Nome, mãe. Header. E aqui está os itens do HTML. Rolandinho Gaúcho, Miguelina, Neymar, Nadine, Rivaldo, Maria do Socorro. Perfeito, vocês podem ver que eu posso ir aumentando a complexidade dessa minha formatação, da minha saída estruturada e o modelo consegue executar perfeitamente.

**[07:34]** Aí depende da saída que eu quero e do que eu vou fazer. Qual meu pós-processamento a partir dessa saída do modelo. Mas saibam que vocês têm essa ferramenta também para utilizar. Não precisem ficar reféns à forma que o modelo quer dar a output dele naquele momento. Não, definam isso, sejam específicos. Eu quero desta forma e o modelo vai responder exatamente como vocês querem. Então é isso por essa aula e nos vemos na próxima.

---

← [Persona, Público e Exemplos](../m02-clareza-e-especificidade/as23-m02-a03-persona-publico-e-exemplos.md) · [Prompt Zero, One e Few-Shot](../m02-clareza-e-especificidade/as23-m02-a05-prompt-zero-one-e-few-shot.md) →
