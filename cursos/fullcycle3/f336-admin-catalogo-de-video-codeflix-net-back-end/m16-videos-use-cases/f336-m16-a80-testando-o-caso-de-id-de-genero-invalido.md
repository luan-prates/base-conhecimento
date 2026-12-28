---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 80
titulo: "Testando o caso de id de gênero inválido"
duracao: "08:21"
status: transcrita
conteudo_id: 10151
video_id: "8e680e44-f6e2-4438-982f-0c7f5e42483b"
temas: []
---

# Testando o caso de id de gênero inválido

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Implementando o update com relacionamentos de gêneros](../m16-videos-use-cases/f336-m16-a79-implementando-o-update-com-relacionamentos-de.md) · [Testando o UpdateVideo recebendo relacionamentos com categorias](../m16-videos-use-cases/f336-m16-a81-testando-o-updatevideo-recebendo-relacionamentos.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos e muito bem-vindas a mais uma aula. Nesta aula a gente vai dar prosseguimento, então, com o nosso teste do Update Genre. E a gente fez um teste aí na última aula, que era o teste aqui com o nosso Update Videos with Genre. E agora a gente vai fazer o teste se esse Genre vier em vaga. Como que a gente faz? A gente vai jogar um exception, que é o exception instalado em Genre em vaga. Então, eu vou vir aqui e fazer Update Videos, Trolls, Trolls, Trolls, Plan, Genre ID, Plan in Vague Genre ID. Plan in Vague Genre ID. Perfeito? Vou colocar esse cara aqui também.

**[00:48]** Beleza, o Example. Beleza. E aí, aqui no Example Genres IDs, eu vou criar um cara novo. var input.invalid.idsBit, que vai ser igual ao... e eu vou criar um outro aqui, né? Vou criar um cara novo. var new.invalid.id, que vai ser um grid new grid. E por que ele vai ser inválido? Porque ele não vai ser retornado no nosso setup do Genre Get IDs By List. Então, aqui eu vou adicionar ele no nosso Example Genres IDs.

**[01:35]** Aí, eu chamo um concat aqui. O concat vai acabar esperando uma nova list ali, new list de idsBit. E aí eu passo esse cara aqui dentro. input.invalid.idsBit. Isso. Na verdade não, né? Isso é o Invalid Genre ID. Invalid Genre ID. Aí, a gente passa aqui. Concatenei aqui, né? Então, esse input aqui vai ser o concatenado do primeiro que a gente tinha com esse segundo. Então, eu vou vir aqui e pegar esse cara e colocar aqui. E bom, feito isso, aqui eu já não vou validar a Watchtouch, porque eu espero, né?

**[02:24]** Que esse cara me retorne um Action. Beleza, o Video Repository vai verificar se ele deu o Get. Já o Repository vai verificar se ele realmente chamou. E aí, aqui o Update ele não vai chamar. É para não chamar, né? Toda a existente da galera é para não chamar também. E aí, só para garantir, a gente verifica, né? O nosso Joint Of Work, se ele não deu o Commit. Opa, sempre faço isso. É o Verify, né? Verify. Aí, a gente vem aqui e chama o Commit. Aí, eu dou Hit.IsAny. E aí, qualquer Cancelation Token que vier está valendo.

**[03:10]** Qualquer Cancelation Token. Beleza. E aí, aqui ao final, eu fecho com um... Na verdade, eu verifico nessa Action... Bom, na verdade eu tenho que chamar a Action antes, né? Tem que vir aqui. Action Should Show Async, né? Vai ser de maneira síncrona. E aí, esse cara aqui... Eu acho até... Vamos só confirmar lá no nosso Update Vídeo. Na verdade, esse cara que a gente está testando a gente já até fez, né? Que a gente pegou ali. Mas é isso. Relative Aggregate Exception. Vamos ver aqui. E na verdade aqui também, né? Com um ID aqui.

**[03:55]** Vou copiar esse carinha aqui também. Belezinha. Então, aqui o Exception que esse cara tem que retornar. A gente já sabe que vai ser um Relative Aggregate Exception. Provavelmente eu vou ter que buscar esse cara. Não, nem precisa. Bom, eu fiz Message. E aí, a Message vai ser exatamente aquela que a gente pegou lá. Relative Genera ID. Relative Genera ID or IDs Not Found. E aí aqui vem os IDs que aqui a gente já sabe que é só um. Que é o Invalid Genera ID. É apenas esse cara. Ah, esse cara aqui tem que ter o Await Chance.

**[04:45]** E é isso. Em tese, é isso aqui que a gente precisa. Vamos ver se vai passar, se realmente vai dar o Exception, se vai chegar aqui bonitinho. Vamos testar todos. Opa, deu um pequeno erro, né? É o mesmo erro, né? Ah, esse cara é um Enumerable. Então agora ele vai parar de retornar. Beleza. A gente volta aqui, roda novamente. Vamos rodar tudo, só pra garantir que tá tudo ok. E quebrou esse cara mesmo, né? Vamos dizer que ele quebrou.

**[05:42]** Esperava, né, um Exception. Mas encontrou um New Reference Exception. Vamos entender o que que houve aqui. Por que que ele encontrou um New Reference? Ah, bom, aqui a gente tá passando, né? O Await dentro daqui. Input Invert. Vou colocar aqui só pra gente dar uma debulgada. Vamos ver o que que tá rolando. Tchã tchã tchã. Esse cara aqui também não precisa ficar aqui. E vamos lá então. No Example.

**[06:29]** Ok, Example Vídeo. Example Genre ID. Invert Genre ID. Ok, gerou um cara. E aqui é pra gerar com todos. Vamos ver aqui. Gerou um, aqui é pra ele gerar com seis. Belezinha, gerou seis. Fechou. Aí criei aqui o nosso input com esses seis. Ah, verdade, verdade. Na verdade aqui, esse carinha já não vai retornar o Geras, né? Porque... Deixa eu mudar isso aqui. Vou pôr It. Aqui pode ser qualquer um, né? Já não vai bater a lista e realmente não quero que bata. Pode ser qualquer um realmente.

**[07:23]** Beleza. Vamos ver agora. Ah, ok. Ah tá, na verdade não era Attritions, não. Acabei não colocando aqui. Ah, esse cara aqui com o Times Verify. Times.never. Na verdade eu já criei por padrão ele é 11, né? Só que o que eu quero na verdade é que ele nunca tenha chamado. Então acho que agora vai. Vamos lá. Ih, belezinha, passou, né?

**[08:13]** E na próxima aula a gente parte então pra questão de relacionamento com categoria. Beleza? Muito obrigado por estar comigo mais uma aula e até a próxima. Valeu, abração.

---

← [Implementando o update com relacionamentos de gêneros](../m16-videos-use-cases/f336-m16-a79-implementando-o-update-com-relacionamentos-de.md) · [Testando o UpdateVideo recebendo relacionamentos com categorias](../m16-videos-use-cases/f336-m16-a81-testando-o-updatevideo-recebendo-relacionamentos.md) →
