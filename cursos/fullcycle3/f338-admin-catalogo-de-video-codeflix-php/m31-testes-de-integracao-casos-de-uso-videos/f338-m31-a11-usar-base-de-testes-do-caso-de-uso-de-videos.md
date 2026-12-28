---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Testes de integração casos de uso vídeos"
aula: 11
titulo: "Usar base de testes do caso de uso de vídeos"
duracao: "04:47"
status: transcrita
conteudo_id: 9050
video_id: "449d5f9a-d3b9-423c-9047-df3a68a1d946"
temas: []
---

# Usar base de testes do caso de uso de vídeos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Testes de integração casos de uso vídeos](f338-m31-testes-de-integracao-casos-de-uso-videos.md)

← [Criar-base-de-testes-do-caso-de-uso](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a10-criar-base-de-testes-do-caso-de-uso.md) · [Usar base de testes do caso de uso de vídeos de atualização](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a12-usar-base-de-testes-do-caso-de-uso-de-videos-de.md) →

## Transcrição

**[00:00]** Vamos continuar aqui então a nossa saga de criação do nosso teste de integração do use case. A gente está fazendo agora o nosso processo de refatoração, onde a gente vai reaproveitar os testes aqui tanto para create quanto para update. Embora a gente não deva pensar em crude, nesse caso aqui em específico, embora tenha uma complexidade bem grande, não deixa de ser um crude. Então, está em paz a gente fazer essa nossa maneira de desenvolvimento aqui. Então, aqui eu vou criar já o nosso create, vou criar aqui o nosso create, que é obviamente escrita pelo item, então create, vídeo, use case, teste, lembra que esse tem que ter o sufixo teste, beleza, exatamente a mesma class que já tinha, deixa eu ver se está como, seletada, dá pra ver?

**[00:48]** Ele está aqui, beleza, só está modified, vamos definir o namespace para ela, o namespace eu posso copiar aqui do outro para aproveitar, a gente não é bobo nem nada. Feito daqui, vou colocar o nome da class, create, video, use case, ele vai estender o nosso BaseVideoUseCase, que é o nosso BaseVideoDeTeste, muito cuidado para trazê-lo correto aqui, está no mesmo namespace, beleza, aí já está daneado, porque como ele pegou do nosso class abstrata, precisa agora ter o nosso create, use case, e precisa ter o nosso input, vou dar um tab aqui para o paletino ajudar, então aqui é a nossa class, é o nosso use case que eu vou testar nesse caso aqui, é esse daqui, deixa eu importar ele do namespace correto, botou o sufixo teste, um teste não é rodar o teste, importou aqui o nosso use case corretamente, beleza, o nosso show, ele quase acertou que ele está utilizando o método set para acertar o nosso DTO, o nosso DTO não tem método set, ele é simplesmente um DTO, DTO tudo tem propriedades públicas, ele quase acertou aqui, vamos fazer, vamos

**[02:29]** ver aqui o nosso BaseVideoUseCase, a gente quer esse cara, vou dar um ctrl x aqui, que é o que eu preciso, e eu dou um ctrl v aqui, e no final retorna o nosso input, hoje eu poderia retornar ele direto também, importar o nosso DTO de entrada, vou mandar aqui o meu nome, e eu vou mandar aqui as outras informações que tem de acordo com essas informações aqui, então o que eu vou passar agora é o nosso, pode ser ajuda? AdWords, Generals, TaskMembers, Video, Trailer, PlannerFile e ThumbHouse, ThumbHouse, perfeito, agora sim está ok, agora estou passando para o nosso Base, as informações que precisa de forma dinâmica, dizendo qual que é o use case e qual que é o nosso DTO, lembrando que nós temos que permanecer na mesma dinâmica, que esses valores do DTO, input, file, enfim, eles são definidos a partir, por exemplo, do nosso Provider, que foi a dinâmica que a gente fez para testar vários casos diferentes, algo bem importante aqui, vamos permanecer na mesma dinâmica, agora é só dar uma conferida aqui, ver se está tudo ok mesmo, se não faltou nada, não tem algo aqui que é específico de um use case para o outro, vou clicar aqui,

**[04:12]** vou vir nesse nosso teste, vou dar um CTRL-ALT-F e vamos cruzar os dedos para ver se vai de primeira, e passou, então rodou 4 testes, 68 seções, de acordo com os nossos Providers, então continua funcionando da mesma forma, então com isso a gente conseguiu abstrair os nossos testes para uma class específica, uma class abstrata, e nela a gente centralizou toda a nossa dinâmica, agora a gente pode aproveitar esse mesmo teste, tanto para cadastro quanto para edição, mas na edição a gente vai pegar alguns bugs ainda, acredite que a gente vai pegar, então é isso aí, e bora para a nossa próxima aula.

---

← [Criar-base-de-testes-do-caso-de-uso](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a10-criar-base-de-testes-do-caso-de-uso.md) · [Usar base de testes do caso de uso de vídeos de atualização](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a12-usar-base-de-testes-do-caso-de-uso-de-videos-de.md) →
