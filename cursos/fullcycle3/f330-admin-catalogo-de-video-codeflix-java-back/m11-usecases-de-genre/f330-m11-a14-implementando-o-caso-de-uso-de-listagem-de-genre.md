---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Usecases de Genre"
aula: 14
titulo: "Implementando o caso de uso de listagem de genre"
duracao: "05:38"
status: transcrita
conteudo_id: 8713
video_id: "8233c5fe-2bf2-4734-b632-f17872a4028c"
temas: []
---

# Implementando o caso de uso de listagem de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Usecases de Genre](f330-m11-usecases-de-genre.md)

← [Testes unitários do caso de uso de listagem de genre](../m11-usecases-de-genre/f330-m11-a13-testes-unitarios-do-caso-de-uso-de-listagem-de.md) · [Boas-vindas ao módulo](../m12-infrastructure-genres/f330-m12-a01-boas-vindas-ao-modulo.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai implementar de fato o nosso caso de uso de listar gêneros né então bora lá vamos deixar nosso teste aqui por ele está quebrando vamos focar agora que na parte main java né e não nos testes vamos criar a nossa pasta aqui chamada list embaixo de retrieve tá e não embaixo de get dentro de list a gente vai começar criando o nosso gênero list output e ele vai ser um record class e ele vai ter então string name boolean is active e list de string que são as categorias categories é na verdade como a gente está preenchendo a listagem nem precisa ter nem precisaria ter categorias né mas vamos deixar aqui porque é para aprenderem também né mas porque eu sempre separo sempre não depende da ocasião mas porque nesse caso eu tô separando a entidade de gênero output que é do get do list porque normalmente no list você não precisa de tanta informação como no get, o get você está realmente pegando recurso por aí a listagem normalmente você está pegando atributos específicos que vão aparecer na lista então você não precisa de todos eles e você poupa poupa trafegar dado desnecessário né então você ganha com rede fica tudo mais

**[01:43]** barato então tem que sempre pensar nisso é created get e vamos pôr aqui o deleted get né então não vou nem pôr o update normalmente no list nem precisa de update legal e também falta aqui o nosso querido construtor, construtor não, factory method né então ele vai retornar um general list output from final general a general, return new general list output, então vamos a general ponto name, a general is active, a general ponto categories ponto string ponto get value do list, a general ponto created get e a general ponto deleted get, legal, e esse cara aqui a gente até pode quebrar uma linha aqui o string pode ficar ali em cima, não tem problema, foi de bola agora a gente vai partir para o nosso caso de uso, então list general use case ele é uma classe abstrata, ele é uma abstração, estende-se de use case, recebe o search query e retorna um pagination de general list output, foi de bola, vou copiar esse nomezinho aqui para facilitar, comand gen, default, list general use case, ele estende de list general use case vou usar a ideia a meu favor aqui implementar o método que está

**[03:26]** faltando, final, e aí aqui é o seguinte, private final general gate, então é um cartão que a gente vai precisar, vamos usar a ideia novamente ao nosso favor, colocar final aqui, object requires no null, boníssimo, então o que a gente vai fazer aqui basicamente é chamar o nosso gateway e converter o resultado para o output então gis.generalgateway.findjo, a gente passa a query para lá e aí chama o map, chamando general list output from, bacana, só isso, vamos lá até o nosso teste, para ver se ele já parou de quebrar, e tem alguma coisa quebrando aqui ah tá, não é total itens, é apenas itens, opa não, na verdade é apenas total, aqui também, total, e aqui, opa, aqui faltou mudar o nome da classe né, então given a reverse query, when calls list general and gateway rows random, errors should return exception, show de bola, vamos rodar aqui os nossos testezinhos, e os três testes passaram

**[05:09]** corretamente, bacana, é bom, é isso, espero, vamos só ver o que é isso aqui, except when lambda can be replaced ah claro, não precisa necessariamente da lambda né, a gente pode remover, a gente não precisa do corpo da lambda, pode remover, mas fica mais clear do outro jeito, mas também funciona, bom espero que vocês tenham gostado, então vejo vocês na próxima aula

---

← [Testes unitários do caso de uso de listagem de genre](../m11-usecases-de-genre/f330-m11-a13-testes-unitarios-do-caso-de-uso-de-listagem-de.md) · [Boas-vindas ao módulo](../m12-infrastructure-genres/f330-m12-a01-boas-vindas-ao-modulo.md) →
