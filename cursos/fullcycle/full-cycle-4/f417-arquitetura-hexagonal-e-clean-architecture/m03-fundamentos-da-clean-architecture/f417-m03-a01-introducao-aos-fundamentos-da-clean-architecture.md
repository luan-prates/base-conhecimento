---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Arquitetura Hexagonal e Clean Architecture"
modulo: "Fundamentos da Clean Architecture"
aula: 1
titulo: "Introdução aos fundamentos da Clean Architecture"
duracao: "04:33"
status: transcrita
conteudo_id: 17338
video_id: "0d9e9fab-a6c6-4d9b-9da1-f60e0d7afda5"
temas: []
---

# Introdução aos fundamentos da Clean Architecture

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Arquitetura Hexagonal e Clean Architecture](../f417-arquitetura-hexagonal-e-clean-architecture.md) › [Fundamentos da Clean Architecture](f417-m03-fundamentos-da-clean-architecture.md)

← [Duplicação de código](../m02-problemas-arquiteturais-no-projeto/f417-m02-a05-duplicacao-de-codigo.md) · [O custo da má arquitetura](../m03-fundamentos-da-clean-architecture/f417-m03-a02-o-custo-da-ma-arquitetura.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos iniciar um novo capítulo dedicado aos fundamentos da Clean Architecture. Nós vamos entender o que é esse conceito, vamos destrinchar, tintim por tintim, o que está dentro desse livro, que é um dos mais vendidos no mundo na área de tecnologia. É um dos best-sellers da área de tecnologia. Esse conceito foi criado pelo Robert C. Martin, ou mais conhecido como Uncle Bob, que eu já mencionei algumas vezes aqui no curso. Ele também é criador do livro Clean Code, que é um dos outros best-sellers. Essa marca Clean é criada por ele. Inclusive, nesse site que está aqui, o cleancoder.com, você vai encontrar tudo em relação ao que ele provê para a comunidade. Ele provê treinamentos, mentorias, consultorias para empresas, cursos para profissionais. E essa página que está aqui é um resumo do Clean Architecture do que você vai encontrar no livro. Então esses trechos que estão aqui Eles estão exatamente no livro, independente se seja português ou inglês da versão que você encontrar. Eu falei no começo do curso, mas eu vou repetir aqui, já que nós estamos falando da Clean Architecture, leia o livro, compre a versão digital, a versão física, isso é muito importante porque serve como complemento ao curso.

**[01:27]** tem muitas coisas que não vão ser abordadas aqui, como o Solid, que está no livro, a história do Uncle Bob, que é muito rica, ele mostra a trajetória dele na área de tecnologia, os desafios, erros e lições que ele foi aprendendo ao longo do tempo, até no ponto de chegar a criar essa marca, porque que ele acabou criando Essa marca do Clean Coder é muito importante, inclusive vai ser muito bom porque você já vai estar com a cabeça mais aberta, já vai ter noção desses conceitos. Na hora que você ler o livro, a sua cabeça vai abstrair muito melhor. Mas leia o livro com calma. Não precisa ler tudo de uma vez, a nossa mente não abstrai essas informações, ainda mais com a riqueza de detalhes que está lá, de uma vez só. A gente entende tudo com calma, dê tempo ao seu cérebro. Então, leia um pouco, leia um pouco, implemente, tente usar isso no seu dia a dia, depois leia mais um pouco, às vezes releia determinadas partes ou reveja as aulas. É assim que a gente vai evoluindo.

**[02:34]** Na verdade, esse Clean Architecture foi criado em 2012, com o lançamento desse livro, mas o Uncle Bob fez a mesma coisa que ele fez com o Solid. No Solid, ele juntou o conceito de vários autores, várias referências da área de tecnologia, para ter um conceito que guia o design do software. Com a Clean Architecture ele fez a mesma coisa. Ele pegou esses conceitos, inclusive a arquitetura hexagonal é um deles, que está dentro da própria Clean Architecture. Ele juntou tudo isso para ter essa arquitetura limpa. Então não significa que se você não estiver fazendo o que ele está dizendo, que você está fazendo uma arquitetura suja. Esse Clean é a marca dele, que ele acabou criando ali no final da década de 80, começo dos anos 90.

**[03:30]** Essa é a empresa que ele mantém mais a família dele. A questão da arquitetura limpa é ter uma arquitetura que sustenta as necessidades do software, que permite que você faça as mudanças ao longo do tempo e o software não sofra com isso. É uma arquitetura sustentável. Então essa questão do ser limpo ou não é apenas o nome do livro. Mas a gente acaba usando o limpo porque faz sentido. Acaba sendo uma forma de dizer que essa arquitetura sustenta as mudanças do software, que é mais fácil mudar o software, que ele tem bons alicerces. Porque muitas vezes nós tendemos a explicar algumas coisas usando palavras que são significativas. Então, acaba fazendo sentido nesse caso, mas não significa que se você não estiver fazendo alguma coisa específica, você está fazendo uma arquitetura suja. Então, vamos entender os fundamentos da Clean Architecture.

---

← [Duplicação de código](../m02-problemas-arquiteturais-no-projeto/f417-m02-a05-duplicacao-de-codigo.md) · [O custo da má arquitetura](../m03-fundamentos-da-clean-architecture/f417-m03-a02-o-custo-da-ma-arquitetura.md) →
