---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Castmembers"
aula: 3
titulo: "Camada aplicação - Cast Member"
duracao: "03:47"
status: transcrita
conteudo_id: 14812
video_id: "7e9a0c09-0ff9-4e9b-9dc6-28a4306c4c27"
temas: []
---

# Camada aplicação - Cast Member

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Castmembers](f345-m07-castmembers.md)

← [Camada infraestrutura - Cast Member](../m07-castmembers/f345-m07-a02-camada-infraestrutura-cast-member.md) · [Sobre agregados e modelos de leitura](../m08-genre/f345-m08-a01-sobre-agregados-e-modelos-de-leitura.md) →

## Transcrição

**[00:00]** Salve, Deus, beleza? Continuamos essa saga aqui, a nossa API do catálogo. Agora vamos terminar a parte de Cast Member com a parte de aplicação, que vão ter ali os casos de uso. Então, já bora aqui para o VS Code. Eu quero deixar as intenções claras em relação a esses casos de uso. A gente vai ter, obviamente, o caso de uso de sync, que vai ser o save. O caso de uso de exclusão, que vai aplicar a exclusão lógica, e aí eu vou ter o caso de uso para poder pegar um cast member, aquela velha história, e aí outro para poder fazer a listagem, né? A listagem de cast members, imaginação, coordenação e tudo mais.

**[00:47]** Esses dois casos de uso de listagem, como a gente já fez, está careca de fazer, eu não fiz a implementação deles, eu só fiz os que são mais importantes aqui, depois para que a gente possa montar a sincronização lá com a parte Kafka e etc. Então, nós temos aqui o caso de uso de Save, mesma história da categoria. Recebo aqui o ID do Cast Member, aí eu crio, verifico se ele existe, se ele não existir eu vou criar, se ele existir eu vou atualizar. Então aqui a parte de criação, o código bem parecido com o que a gente fez no microserviço anterior, e aqui nós estamos trabalhando sempre com CQS. Eu não vou retornar dados aqui, para poder não colocar a responsabilidade de consultar dados no caso de uso que é de mutação.

**[01:40]** No update também é a mesma coisa, mas aqui a gente está acrescentando que ele não foi criado, o que foi criado. Enfim, a gente tem também aqui os dados que são recebidos. No caso do Cast Member ID está sendo validado a leção UI de versão 4. Aí tem o type aqui, que eu estou só verificando se ele é um inteiro, e aqui tem a tipagem dele, vai ser validado pelo objeto de valor, enfim, o que a gente já fez aqui no curso. E também tem aqui o teste de integração, utilizando o helper que foi gerado, que é um teste bem simples de como criar um cast member e de atualizar, tem o teste unitário também. No caso da exclusão, sempre nós vamos trabalhar com a exclusão lógica.

**[02:28]** Então vai fazer o update, marca o agregado como excluído e pronto. Então tem esse teste aqui também. No caso de fazer as listagens, como eu já falei, a gente tá careca de saber, mas só pra deixar claro, vai ser idêntico ao que a gente fez em categoria. Então se você quiser pegar um, é só mudar aqui só o nome, utilizando aqui o scope ignore soft deleted, e no caso da listagem também, aí não é list all, nós não vamos listar todos os cast members, porque a tendência é que a gente tenha uma lista muito grande, porque isso é totalmente inviável, que a gente retorne isso. Vai ser somente list cast members baseado com os filtros, que a gente já sabe fazer aqui no curso. Então, aqui a gente fecha o cast member.

**[03:14]** Então, a gente vai criar aqui o restante. Nós vamos criar gênero e vídeo depois de gerar a aplicação do Nest. E aí vão ter muitas coisas legais vai envolver test data builder vai entrar a parte do Java que a gente tinha falado lá no começo, não sei se eu anotei aqui mas aqui na parte do aqui ó, Java, eu anotei tinha isso na memória, nós vamos usar aqui o Kafka Streams, show de bola pessoal então vamos seguindo a nossa saga é isso aí e até a próxima

---

← [Camada infraestrutura - Cast Member](../m07-castmembers/f345-m07-a02-camada-infraestrutura-cast-member.md) · [Sobre agregados e modelos de leitura](../m08-genre/f345-m08-a01-sobre-agregados-e-modelos-de-leitura.md) →
