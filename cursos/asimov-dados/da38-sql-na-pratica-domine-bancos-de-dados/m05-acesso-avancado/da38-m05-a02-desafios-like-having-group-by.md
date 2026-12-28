---
tipo: aula
curso: "Analista de Dados"
disciplina: "SQL na prática: domine bancos de dados PostgreSQL e pgAdmin"
modulo: "Acesso Avançado"
aula: 2
titulo: "Desafios LIKE, HAVING, GROUP BY"
duracao: "03:09"
status: transcrita
conteudo_id: 843
video_id: "14187fdf-51ec-46d4-baf4-0b5f13cc66e1"
temas: []
---

# Desafios LIKE, HAVING, GROUP BY

[Analista de Dados](../../00-analista-de-dados.md) › [SQL na prática: domine bancos de dados PostgreSQL e pgAdmin](../da38-sql-na-pratica-domine-bancos-de-dados.md) › [Acesso Avançado](da38-m05-acesso-avancado.md)

← [Um pouco mais sobre LIKE](../m05-acesso-avancado/da38-m05-a01-um-pouco-mais-sobre-like.md) · [Solução dos Desafios – Parte 3](../m05-acesso-avancado/da38-m05-a03-solucao-dos-desafios-parte-3.md) →

Material: <https://drive.google.com/drive/folders/1gLhyMiPEVr5q8lPBFwGT3rDRnJyp4KJD?usp=sharing>

## Transcrição

**[00:00]** Fala pessoal, sejam bem-vindos a mais uma aula onde a gente vai exercitar pela terceira vez, né, o nosso terceiro questionário as keywords LIKE, HAVING e GROUPBY que a gente aprendeu anteriormente aqui sobre SQL. Então, sem mais delongas, eu vou lendo as questões com vocês, vocês pensem como vocês resolveriam elas e na próxima aula a gente resolve elas juntos aqui com vocês, tá? Se tiverem dúvidas, pesquisem, vão atrás e qualquer coisa na próxima aula, assistam a solução e se ainda assim não entenderem, a gente conversa um pouquinho mais nos comentários do vídeo, beleza? Então, vamos lá! Questão 1, eu quero que vocês me retornem quais países têm mais de 5 clientes e dentro dessa condição ou seja, a primeira pergunta que vocês têm que fazer em formato de código quais países têm mais de 5 clientes e dentro dessa condição, quantos clientes eles têm?

**[00:52]** Quantos cada país tem, beleza? Questão 2, conte quantos clientes existem em cada país. Essa é uma questão que ela complementa a nossa questão 1, mas é importante a gente dar uma olhadinha. Questão 3, selecione todos os clientes que têm A, a letra A no início do nome do cliente ou B no início do nome do contato. Vocês podem ver que aqui a gente tem uma condicional que a gente já estudou anteriormente e aqui a gente vai provavelmente utilizar traços do LIKE, beleza? Questão 4, liste o número de clientes em cada cidade que tenha mais de 2 clientes. Ou seja, novamente, ela segue o mesmo traço da nossa questão 1, onde a gente faz uma condicional no caso a condicional agora está invertida, então primeiro a gente tem que checar cada cidade que tem mais de 2 clientes.

**[01:39]** Tendo esse conhecimento, a gente sabe quais cidades têm mais de 2 clientes e a gente vai lá e lista o número de clientes em cada uma dessas cidades citadas, tá bem? Questão 5, selecione todos os clientes que estão localizados em Brasil e cujo código postal não está vazio, tá beleza? Então pessoal, o que eu peço para vocês? A maioria das condições aqui, elas vão utilizar conceitos que vocês aprenderam anteriormente como AND e OR, vocês podem ver nitidamente na questão 3 e na questão 5. Vão ter conceitos aqui que vocês vão ter que exercitar mais a mente como a questão 1 e a questão 4, porque vocês vão ter que fazer uma condicional atrás da outra e fazer uma lincagem de alguma maneira, tá?

**[02:26]** Então pesquisem sobre esse táxi, perguntem, conversem aqui nos comentários que acho importante essa parte de tu exercitar e chegar na própria conclusão. E a questão 2 é a questão mais simples que a gente tem, que ela basicamente complementa a questão 1 e a questão 4, beleza? Então na próxima aula eu vou estar resolvendo passo a passo com vocês, vai ser uma aula um pouquinho mais demorada de solução e migalha a migalha com vocês para vocês entenderem esses pontos, principalmente acho que da questão 1 e da questão 4 porque são questões mais complexas, tá? Então muito obrigado, boa sorte nos exercícios, abre o teu PGE Admin e vai testando, tá beleza? Isso daqui são todos os exercícios envolvendo a tabela Customers como a gente viu anteriormente e é basicamente isso, tá? Então muito obrigado quem acompanhou até aqui e até a próxima.

---

← [Um pouco mais sobre LIKE](../m05-acesso-avancado/da38-m05-a01-um-pouco-mais-sobre-like.md) · [Solução dos Desafios – Parte 3](../m05-acesso-avancado/da38-m05-a03-solucao-dos-desafios-parte-3.md) →
