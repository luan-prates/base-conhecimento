---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Vídeos - Repository"
aula: 32
titulo: "Implementando a paginação da busca no Video Repository"
duracao: "05:33"
status: transcrita
conteudo_id: 10395
video_id: "a50274fe-8a63-4e2c-84f9-8b9b74b6026f"
temas: []
---

# Implementando a paginação da busca no Video Repository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Vídeos - Repository](f336-m17-videos-repository.md)

← [Testando a paginação na busca do Video Repository](../m17-videos-repository/f336-m17-a31-testando-a-paginacao-na-busca-do-video-repository.md) · [Testando a busca textual no Video Repository](../m17-videos-repository/f336-m17-a33-testando-a-busca-textual-no-video-repository.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, sejam muito bem-vindos, muito bem-vindos a mais uma aula. Nessa aula aqui a gente vai dar para o segmento, na última aula a gente terminou ali a parte dos testes. Deixa eu só pegar aqui. Quebraram, né, os nossos testes ali da paginação. Lá no nosso search, né. Search paginado. Está quebrando, né. Enquanto que os outros, aí vamos rodar todos só para demonstrar. Os outros seguem passando, né. É até bom rodar todos para a gente garantir que as outras questões continuam tudo ok. E esse carinha, na última aula a gente escreveu o teste, né. E aí, com certeza, escrevemos o teste e ele está quebrando. Vou só, vamos nesse teste aqui. Beleza, e vamos lá no nosso repositório, então, implementar, né. E o que a gente quer? A gente quer paginar.

**[00:46]** Então tem algumas coisas que a gente tem que fazer aqui. A primeira parte, então, bom, eu vou precisar paginar e eu também vou precisar do total. Então vou acabar já quebrando esse carinha em dois. Mas primeiro vamos fazer o cálculo aqui da questão da paginação. Por exemplo, eu vou colocar aqui print to get. Na verdade nem precisa, né. O nosso input a gente tem o per page, que já vai ser a quantidade que eu quero pegar. Eu vou colocar aqui to skip. E aí vamos fazer o cálculo de quanto que a gente tem que pular, né. E quanto que a gente vai pular, por exemplo. Se eu estou na página 1, eu não pulo ninguém e pego os 5 primeiros. Se eu estou na página 2, eu pulo 5 e pego o segundo grupo de 5.

**[01:33]** Então o que eu vou fazer aqui, vai ser de fato aquilo ali que o Copardo já colocou aqui, mas vamos lá. Vai ser o meu input.page, né. Que aí é qual a página que eu vou pegar. Eu venho aqui e tiro 1, porque, por exemplo, se eu quero pegar a primeira página, significa que eu não quero pular ninguém. Então a primeira página não pula ninguém. Na segunda, eu pulo 5. Então por isso que a gente está tirando 1 aqui, né. Porque se for o primeiro vai ficar 0. E aí vezes a quantidade, né, por página. Input per page. Ok, isso aqui é o tanto que a gente vai pular então, to skip. Aqui então, eu já não vou dar o to skip aqui tão rápido assim, né. Eu vou pegar o itens, que ele vai gerar um ICarryable. E aí eu vou chamar ele, na verdade, de carry. E aqui embaixo eu vou fazer a minha carry, né.

**[02:23]** Então carry, ponto. E aí a gente tem o skip. Deixa eu só confirmar se é o skip. O compiler está preenchendo, mas eu não sei se ele está preenchendo. Se existe de fato, ele está inventando aqui. Ah, na verdade é por causa disso, né. Não era a weight aqui. E aí então, eu vou realmente dar o skip. E pular o tanto que eu coloquei para pular. E vou dar um take, que é para pegar somente os próximos 5. E aí eu pego a quantidade por página. Até aqui está belezinha. Então esse aqui vai ser, serão os meus itens. Então aqui eu posso fazer, na verdade, carry igual. E aí das duas uma, né. Mas por enquanto eu posso já pegar os itens aqui. Vamos lá, var itens. E ao final disso aqui eu posso dar um toListChasing.

**[03:09]** ToListChasing, passando o meu cancelation tudo. E aí, claro né, dá o weight aqui. Porque eu não quero retornar o task. E aí ali embaixo, vai rolar né, o item vai ser passado aqui. Tudo belezinha. Só que a gente tem esse count, né. Esse count do item já não funciona mais. Porque como eu dei um take 5. Eu vou pegar apenas os 5 próximos itens. Então eu já sei que o meu count vai ser 5 ou menos, né. Então esse count aqui já ficou furado. O meu count tem que ser de tudo, né. De todo o total que está ali no banco. Antes de eu fazer isso. Então o que eu vou fazer, antes de eu fazer isso aqui. Eu vou fazer que o count vai ser igual a carry.count Então eu já vou executar a carry, pegar tudo que eu tenho no banco.

**[03:57]** E fazer um count deles. E depois eu vou pegar os itens filtrando. Então esse cara aqui, na verdade, eu vou acabar trazendo o count. E bom, dito isso, feito isso. É para os nossos testes passarem. E o restante continuar ok também. Vamos verificar se é isso realmente que está acontecendo. Tchá, tchá, tchá. E belezinha. Então de fato, né. Quando eu, por exemplo, coloquei para ele gerar 10. Falei para pegar a primeira página. Pegar de 5 em 5. E eu esperava que ele retornasse 5. Ele deu certinho. Quando eu falei para ele gerar 7. Pegar a segunda página de 5 em 5. Esperava que ele retornasse 2, né. Porque se eu tenho só 7 itens.

**[04:43]** Eu vou pegar a segunda página de 5 em 5. E aí a gente está voltando. E enquanto isso, né. Ele está realmente trazendo o count aqui. Vamos ver aqui. Count, count, count. Será que eu não testei o count? Aqui, total, né. O total realmente é os itens que eu criei, né. Então o total sempre vai trazer tudo. Na verdade. Como é que eu não estou aplicando nenhum filtro. Ele vai trazer todos os itens que eu criei. Na hora que a gente começar a trabalhar com consultas um pouco mais elaboradas. Com filtro por nome ou algo assim. Aí a gente vai começar a realmente esse count. Ele tem que ser só o total filtrado. Beleza? Mas bom, era isso nessa aula. Espero que você tenha gostado. Na próxima aula a gente parte para as outras consultas.

**[05:29]** E já já a gente mata também esse carne aí. Obrigadão, abração e até a próxima aula.

---

← [Testando a paginação na busca do Video Repository](../m17-videos-repository/f336-m17-a31-testando-a-paginacao-na-busca-do-video-repository.md) · [Testando a busca textual no Video Repository](../m17-videos-repository/f336-m17-a33-testando-a-busca-textual-no-video-repository.md) →
