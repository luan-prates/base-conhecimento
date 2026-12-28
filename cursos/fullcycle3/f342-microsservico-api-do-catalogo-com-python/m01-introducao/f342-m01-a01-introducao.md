---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Python ( Back-end )"
modulo: "Introdução"
aula: 1
titulo: "Introdução"
duracao: "04:50"
status: transcrita
conteudo_id: 14926
video_id: "6387798f-8611-42e8-a749-58eea53f1f38"
temas: []
---

# Introdução

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Python ( Back-end )](../f342-microsservico-api-do-catalogo-com-python.md) › [Introdução](f342-m01-introducao.md)

[Diagrama C4](../m01-introducao/f342-m01-a02-diagrama-c4.md) →

## Transcrição

**[00:00]** Fala pessoal, beleza? Tudo bem com vocês? Finalmente estamos gravando aqui a segunda parte do nosso projeto prático. Se você não assistiu ainda, eu recomendo, e é sim um pré-requisito para esse curso aqui, que você assista a parte 1 desse nosso projeto, tá bom? Inclusive, tem até o nosso repositório aqui no GitHub, CodeFlix Catalog Admin. Nessa primeira parte, foi quando a gente construiu aquela API de administração do catálogo de vídeos. Então, seria uma API para que alguém, digamos assim, um cliente interno, um staff ou um administrador, pudesse registrar vídeos no nosso catálogo. Então, a gente trabalhou um pouco com integração com o RabbitMQ, a gente trabalhou bastante com a parte de business, clean architecture, todas essas coisas. E interessante desse novo projeto agora é que a gente vai trabalhar um pouco mais com a parte de infraestrutura.

**[00:47]** Então ele vai ser um pouco mais leve nessa questão do DDD, Clean Arc e tudo mais. Não tem muita regra de negócio, porque essa nova API vai ser simplesmente uma API de listagem de vídeos, tá bom? E mais pra frente a gente vai ver o diagrama C4 de novo, então você vai relembrar, a gente vai ver os componentes que a gente vai trabalhar, mas eu queria primeiro nessa aula aqui dar um breve, primeiro um pouco de informações. Primeiro essa que eu já dei, de que você tem que assistir as aulas aqui do CodeFlix Catalog Admin, senão eu acho que vai ficar um pouco difícil de acompanhar, mas de novo, se você achar que não, ah não, não quero, só quero ver essa parte agora trabalhar com Kafka, vai trabalhar com Elasticsearch, tudo bem, por sua conta e risco, mas lembre disso, lembre que a gente tem aqui todo esse repositório com código do nosso outro projeto, você pode dar uma olhada aqui, e falando em repositório, atualmente ainda não está 100% terminado, mas eu estou tentando deixar esse repositório aqui, o CodeFlix, listagem de vídeos de gravação, que é o referente a esse curso aqui, tá bom?

**[01:45]** Eu estou querendo deixar ele um pouco mais organizado. Então, se você perceber, você vai ver que a gente tem várias brands, uma para cada módulo, tá bem? E depois vão ter mais brands conforme eu estiver aqui desenvolvendo e gravando. E além disso, eu também coloquei tags, praticamente uma para cada, digamos assim, coisinha que a gente faz. Então, infelizmente, aqui no GitHub ele não mostra logo do lado a anotação, mas acho que se eu botar aqui... Ah, logo do lado a anotação, mas acho que se eu botar aqui, ah perfeito se eu clicar aqui ele mostra, olha só a tag 7.3 é da aula 7.3 então eu vou tentar seguir bem essa ordem aqui que eu acho que vai ficar muito fácil pra vocês, por exemplo verem que a aula 7 é o melhor a terceira aula do módulo 7 é referente a esse código aqui, o que está nesse commit vamos abrir aqui por exemplo tem o source code aqui, eu acho que dá até pra comparar com outro commit, se você quiser, com outra tag, enfim. E eu também faço vários pull requests, um pra cada módulo conforme eu vou terminando eles.

**[02:31]** Então, eu tô dando essa introdução aqui só porque às vezes você acaba se perdendo, principalmente nessa parte que a gente vai mexer muito com infraestrutura, vai usar bastante Docker, bastante arquivo de configuração muitas vezes, ah, vou pegar um arquivo de configuração aqui, lá do próprio Debusion da empresa que mantém o Debusion e as vezes mudou uma coisinha ou outra você digitou um negócio errado e não entende porque não está funcionando, então acho que isso aqui vai facilitar bastante para você, tá bom, você ter isso aqui como referência conforme você vai desenvolvendo o seu projeto também, tá bom no seu próprio repositório. E eu comentei por alto que no nosso primeiro projeto a gente trabalhou bastante com essa parte de business, de domém, e agora vai ser um pouco mais leve em relação a isso. Não significa que a gente não vai ter, mas vai ser bem, bem mais leve. Vocês vão perceber conforme a gente vai andando que é um pouco mais rápido assim, tá bom? Não vai ser tanto aquela coisa de domínio, todos os testes unitários para todas as validações do domínio e tudo mais.

**[03:27]** Então a gente vai estar construindo essa API para listar os vídeos que foram registrados lá pelo nosso outro projeto, tudo bem? E a gente vai utilizar algumas tecnologias como Kafka, Kafka Connect, Elasticsearch, o Elasticsearch Sync, o Elasticsearch Sync Connector, algo assim. Enfim, se esses nomes não estiverem fazendo muito sentido ainda, a gente tem curso na plataforma também sobre essas tecnologias, beleza? Então, por exemplo, eu sei que tem curso de Kafka, eu sei que tem curso por exemplo de Docker, que a gente vai usar bastante também. Eu quero deixar claro que esse curso aqui, ou melhor, esse projeto, não é um curso teórico sobre essas tecnologias. Então, eu mesmo não sou um grande expert em Elasticsearch, longe disso, Kafka e tudo mais. A ideia é a gente ver como a gente consegue utilizar isso em um projeto, tá bom? Quando chegar o diagrama C4 vai ficar mais claro ainda. Então é como a gente consegue utilizar essas tecnologias para implementar o nosso projeto no fim das contas.

**[04:27]** E mesmo que você não entenda 100% de todas as configurações, não seja um expert naquilo, isso já te ajuda no dia a dia a entender as possibilidades que você tem de resolver um certo problema, tá bom? Ou seja, quais as soluções que você pode aplicar. Então, chega de falação, na próxima aula a gente vai ver um pouco mais sobre o diagrama e um pouco mais sobre o que a gente vai fazer. Então, aqui o importante é você lembrar que tem esse repositório aqui, o nosso código atual. Lembrar que esse curso é a segunda parte de um curso maior, digamos assim, de um, como posso dizer, uma trilha maior. E espero que vocês gostem e vejo vocês na próxima aula.

---

[Diagrama C4](../m01-introducao/f342-m01-a02-diagrama-c4.md) →
