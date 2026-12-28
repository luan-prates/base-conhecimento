---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Projeto prático - Python ( Back-end )."
modulo: "Introdução"
aula: 2
titulo: "Contexto codeflix"
duracao: "04:36"
status: transcrita
conteudo_id: 12292
video_id: "b989779e-df1c-49db-877a-eabe045ebb09"
temas: []
---

# Contexto codeflix

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Projeto prático - Python ( Back-end ).](../f341-projeto-pratico-python-back-end.md) › [Introdução](f341-m01-introducao.md)

← [Introdução](../m01-introducao/f341-m01-a01-introducao.md) · [C4 do backend admin](../m01-introducao/f341-m01-a03-c4-do-backend-admin.md) →

## Transcrição

**[00:00]** Então, pessoal, pra entender melhor onde o nosso sistema, ou o sistema que a gente vai implementar, está encaixado dentro da nossa empresa, a gente tem aqui esse diagrama C4. Ele aqui, você vai ver que tem vários componentes, mas a gente vai passar aqui rapidinho, um por um, e eu acho que vou deixar muito mais claro qual que é a nossa função aqui dentro, tá bom? Então, começando aqui no canto esquerdo superior, eu vou dar um zoom, você vê que a gente tem o nosso assinante, ou seja, ele assina a nossa plataforma e ele interage com esse sistema aqui, justamente, que é um sistema responsável pelo gerenciamento do plano das assinaturas. Ele também vai interagir com o nosso front-end do catálogo de vídeos, ou seja, basicamente, quando você entra em algum serviço de streaming e você vê todos aqueles vídeos lá, aqui no caso é uma aplicação React, é isso que vai estar mostrando pra esse nosso assinante quais são os vídeos que ele pode assistir.

**[00:50]** E é claro que essa aplicação front-end também vai interagir aqui com uma aplicação back-end, o nosso API do catálogo de vídeos, e é interessante que ela é uma API que vai ser somente de leitura, tá bom? A gente vai entender mais pra frente como isso funciona, mas basicamente ela busca desse banco de dados aqui, que vai ser alimentado através de um Kafka Connect, olha só quantos componentes, e vai buscar justamente quais são os vídeos disponíveis que esse usuário aqui pode assistir. E a gente vai ver também que tem, deixa eu ir aqui pra direita, essa parte de administrador dos assinantes, tá bom? Então você vai ver que é uma persona que interage também com esse sistema de gerenciamento de planos, mas provavelmente com permissões e autorizações diferentes, então ela vai estar ali gerenciando os planos dos nossos assinantes.

**[01:35]** É diferente do nosso aqui, que seria um usuário normal, digamos assim. E a gente tem aqui na direita o administrador do catálogo de vídeos, que vai interagir com um front-end também, aqui o admin do catálogo de vídeos, mais uma vez uma aplicação em React, e essa aplicação vai falar também com o nosso back-end, ou o admin do catálogo de vídeos. Esse é o projeto que a gente vai estar implementando, é justamente o back-end pra administração do catálogo de vídeos, e você vai ver que ele tem algumas funções aqui, deixa eu tirar um pouquinho o zoom pra gente conseguir ver tudo, ou melhor, botar aqui pra direita, então ele vai fazer toda a questão justamente de gerenciar gêneros, categorias, os vídeos e o elenco daqueles vídeos, e além disso, ele tem várias interações aqui com, por exemplo, o nosso encoder de vídeos, que vai ser um serviço separado, responsável por pegar um arquivo de vídeo, por exemplo, raw, ou seja, cru, e codificar ele pro formato mpeg-, que é um formato muito utilizado hoje em dia pra fazer streaming de vídeos, onde ele quebra um arquivo em vários e milhares de pedaços, pra que o cliente final não precise baixar o arquivo inteiro de uma vez, mas na verdade baixe vários pedacinhos dele, e assim a gente consiga fazer um streaming.

**[02:45]** Além disso, nosso componente de administração também interage aqui com um bucket de armazenamento de vídeos raw, ou seja, sempre que a gente fala de raw é porque a gente tá falando do vídeo não codificado, então assim, finge que o vídeo veio em mp4, não sei. Então, aqui o nosso container vai ser justamente responsável por armazenar esses vídeos em mp4, ou seja, não codificados. E a gente tem aqui, no lado esquerdo, o contrário, o container dos vídeos que vão estar já codificados, que é justamente onde o encoder vai salvar aqueles vídeos depois de terem sido codificados. E aí você vai ver que tem várias setinhas aqui sobre os eventos que são realizados entre esses dois componentes, por exemplo, o nosso catálogo de vídeos pode avisar que o administrador fez um novo upload de algum vídeo em formato cru. E aí isso pode fazer aqui, ó, publicar um novo evento, que o vídeo foi enviado, pra depois o nosso codificador poder baixar esse vídeo quando ele terminar de ser enviado.

**[03:39]** Então, é assim que esse sistema vai se conversar e todos esses eventos aqui a gente vai entender mais pra frente, mas é basicamente essa interação que vai ter entre o nosso sistema. E um outro ponto que faltou aqui foi falar que todos eles vão estar utilizando o nosso Key Cloak, todos não, perdão, os sistemas principais que precisam de alguma autenticação. Então você vai ver várias setinhas aqui vindo pro Key Cloak, que é uma solução open source de autenticação e permissionamento de aplicações. Então assim a gente teve uma visão geral de como o nosso sistema empresarial funciona e também de qual que o nosso time vai estar responsável, que é como se fosse esse sistema aqui, só o back-end da parte de administração de vídeos, mas a gente também vai ter sim que interagir com o Key Cloak, por exemplo, pra fazer a nossa autenticação e vai ter também que interagir com esse banco de dados que vai ser utilizado pelo Kafka Connect pra fazer a replicação desses dados pra outros serviços.

**[04:31]** Enfim, é bastante coisa pra gente ver ao longo do curso, mas eu acho que já está na hora da gente começar e colocar a mão na massa.

---

← [Introdução](../m01-introducao/f341-m01-a01-introducao.md) · [C4 do backend admin](../m01-introducao/f341-m01-a03-c4-do-backend-admin.md) →
