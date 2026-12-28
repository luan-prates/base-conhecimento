---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Vídeos - Repository"
aula: 14
titulo: "Finalizando o teste do update com os value objects e entidades"
duracao: "10:40"
status: transcrita
conteudo_id: 10351
video_id: "e77d4605-0a28-4598-964f-4f97fa541349"
temas: []
---

# Finalizando o teste do update com os value objects e entidades

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Vídeos - Repository](f336-m17-videos-repository.md)

← [Testando o update com os value objects a entidades da agregação](../m17-videos-repository/f336-m17-a13-testando-o-update-com-os-value-objects-a.md) · [Implementando o Update com os relacionamentos](../m17-videos-repository/f336-m17-a15-implementando-o-update-com-os-relacionamentos.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nessa aula aqui, a gente vai dar para o segmento ali, na última aula a gente acabou parando ali que a gente estava recebendo esse erro, né? A gente tentava rodar o nosso set, ele ia lá, ia startar, tchá tchá tchá, e de repente, né? Chega o nosso erro aí. Poxa, como assim, né? Ele tentou, tentou atualizar, né? Ou deletar um item que não está no store. Esse aí é um probleminha que a gente enfrenta com agregados mais complexos, como esse nosso, né? Porque, por exemplo, a gente vai ter sub-entidades ali, como a mídia, também é o trailer, e essas sub-entidades, entidades dentro do nosso agregado, aí a gente precisa lidar com elas também.

**[00:47]** E, neste caso em específico, vai ser uma boa ideia a gente manter o tracking do Agency Framework porque, por exemplo, se a gente não tinha uma mídia daquele agregado que a gente criou, o Agency Framework não vai saber, e foi o que aconteceu aqui, né? A gente acabou atualizando, colocando uma mídia, e a gente não tinha. Como o Agency Framework não está trackeando, ele não sabia. Na hora que eu dei update, ele achou que era para atualizar todas, né? Todas as entidades que tinham alterações naquele pool ali, e pegou tudo e deu update, né? Então ele acabou aí, por isso que deu esse erro. Está tentando atualizar algo que não existe. Então, bom, só vou fazer aqui para a gente ver. Então, primeiro, eu vou ter que recuperar do banco de dados esse cara antes de atualizar ele. Por que a gente vai fazer isso? No código, no código de produção lá no nosso use case, sempre que a gente vai alterar algum agregado, a gente vai receber um ID, vai buscar no banco, vai trazer do banco, vai fazer as alterações necessárias e vai salvar no banco de volta, né?

**[01:39]** Então, é exatamente por isso que não tem importância a gente fazer isso fazendo aqui do banco de dados. A gente vai trazer um novo agregado do banco de dados para que a gente consiga manter o tracking do Agency Framework. Senão ele perde o tracking e aí ele realmente não vai conseguir salvar. Mas na nossa aplicação, eu sempre vou estar editando algo que veio do banco através do... Se eu for salvar com o Entity, provavelmente eu trouxe com o Entity também, né? Se a gente fosse usar, tipo, trazer com outro ORM e usar o Entity, a gente usaria outras maneiras. Mas é que a gente não precisa lidar com essa complexidade, porque a gente vai trazer com o Entity e salvar com o Entity, ok? E na maioria dos casos vai ser isso também. Pelo menos o GetById ali do repositório, que está no domínio, vai usar a Entity. Mesmo que a gente esteja usando alguma abordagem de leitura separada, a gente ainda vai usar o Entity ali, beleza?

**[02:25]** Então vamos lá. Na verdade aqui, para a gente parar de obter esse erro, eu vou acabar tendo que pegar novamente aqui a entidade. Então eu vou usar o nosso DBContext novo aqui, o do Action. Não sei por que ele está tão longe, né? Vamos trazer ele mais para perto. E aí, aqui, eu vou fazer o seguinte. Var SaveVideo vai ser igual, e aí a gente pega o nosso DBContext e aqui a gente faz o seguinte. Vem aqui no vídeos. Vídeos. Single, pode ser só single, né? Que a gente já pensa que ele vai estar aqui. Ah, deixa eu só. Acho que está ok, né? O zoom está ok. E aí, eu vou trazer o vídeo, né?

**[03:11]** Vídeos. Onde o vídeo.id é igual ao nosso ExampleVideo. Então eu já vou trazer o SaveVideo. Vai ser no SaveVideo que eu vou fazer as alterações. Não vai ser no ExampleVideo mais. Então vamos colocar esse cara aqui. Vídeo Update. ExampleVideo. Belezinha. Opa, é, isso aqui não daria certo, né? Então, beleza. Então agora eu vou acabar atuando em cima do nosso SaveVideo. Então vamos lá, vamos rolar esse cara. E bom, o erro que ele deu, né?

**[03:58]** Poxa, tentar atualizar ou deletar uma entidade que não existe. Ele manteve o mesmo erro ali. E aí, como que a gente vai resolver? Porque, na verdade, a gente ainda não solucionou 100%, né? Por mais que a gente está usando o SaveVideo aqui, a gente ainda precisa fazer algumas configurações, né? A primeira delas vai ser aqui no vídeo, né? Vai ser falar que o nosso id não é gerado automático. Isso aqui, ele acaba precisando que a gente avise para ele, para ele não tentar fazer os relacionamentos com o id automático. Então aqui eu tenho o valueGeneratedNever. Então esse valor de id nunca vai ser gerado automaticamente. Eu já deixo isso aqui avisado. Outra coisa também, eu vou ter que colocar aqui o relacionamento com as minhas entidades.

**[04:47]** Que vai ser o nosso builder.hasOne. E aí a gente pode colocar aqui a mídia, né? x.mídia. Eu tenho uma mídia, né? Eu posso usar o withOne, porque a mídia também vai pertencer a esse cara. E aqui eu posso usar o foreignKey. hasForeignKey. E quem vai ter a foreignKey, na verdade é a nossa foreignKey para a mídia, né? Quem vai ter vai ser o vídeo apontando para a mídia. Por isso que a gente coloca assim. Além do mídia, a gente vai ter o trailer. E aí a mesma coisa. hasForeignKey. Outro ponto também é que a gente não precisa ficar adicionando esses caras, né?

**[05:32]** É para a gente deixar o include automático. Então eu vou vir aqui, eu vou fazer o builder.relation. Deixa eu só vir aqui. É, acho que não vai ser relation não. Deixa eu só... Ah, é navigation, na verdade. builder.navigation. E aí, navigation para mídia, eu coloco autoinclude. Também builder.navigation para trailer. Também autoinclude.

**[06:22]** E bora. E bora lá então, fazer o nosso teste novamente e ver o que está rolando. Só vir aqui, né? Estou atualizando o save de vídeo, save de vídeo. Trouxe aqui do vídeo, aí eu dei o single, agora já está com autoinclude. E ele aqui, agora ele mudou o erro, né? A gente vê que ele deu certo, agora ele conseguiu se achar. Então, a gente vê que foram essas propriedades, né? Eu acho até que se eu tirar, por exemplo, essa daqui, eu acho que ele voltaria a dar o erro. Deixa eu só fazer um teste. Ah, na verdade não precisava rodar tudo, né? Acabei clicando para rodar tudo. Deixa eu pausar e rodar só os nossos testes aqui. Pausar, rodar somente esses caras.

**[07:20]** E aí, a gente vê... Ah, tá. É que ele passou, né? Agora ele está dando outro erro, mas é um erro um pouco mais na frente ali. Mas aqui, acho que... Vamos tirar esses carinhas aqui. Acho que esses carinhas de relacionamento aqui estavam fazendo a diferença. Mas aqui a gente vê que esse erro já foi lá na parte da assertion, né? Ele conseguiu atualizar tranquilinho e lá na parte da assertion que ele acabou dando o erro. Aqui, isso. Então, essa configuração de relacionamento que a gente fez aqui agora, ela foi, né? A falta dela era a principal razão ali dos problemas, né? Agora ele já está tranquilo. Mas aí é bem importante também, por isso que é velho o Generated Never, para informar o ente que esse valor nunca vai ser gerado automático.

**[08:05]** Às vezes ele... Para a gente colocar a gripe, às vezes ele pode entender que sim, né? Em alguns momentos ele entende que sim. Inclusive para os relacionamentos com outras tabelas, ele acaba tentando colocar um número temporário ali que não dá certo. Enfim, vamos voltar aqui no nosso teste. Aqui ele está reclamando, né? Opa, na verdade... Vamos fazer passar. Cadê? Fazer pelo menos passar essa parte do upgrade. Tchan, tchan, tchan. Então aqui, né? Aqui ele está reclamando que o thumb, né? Esperava que fosse um string, mas está abrindo algo com tex. É porque, na verdade, eu acho que eu escrevi errado aqui os assertions. E perdão, né? Acabou que o thumb aqui ficou chudo e bital, né? Mas, na verdade, o thumb é thumb.peth, né? Thumbhouse também é thumbhouse.peth. O banner também é banner.peth. Aqui o media...

**[08:53]** O media está certo, sai o peth. Encoded, status, aqui está certo, né? Aqui a gente pode ver, bom... Vou dar uma certeza que vem, né? Vamos lá. Ele vinha passando, né? Então agora está tudo ok com os nossos testes. O problema era esse, né? Era que a gente tem que manter o entity traqueando esse cara para ele conseguir trabalhar certinho. Mas na nossa aplicação, nos nossos use cases, o entity vai estar traqueando ali. Com certeza, né? Porque a gente vai ter que puxar do banco. Aí o entity que pega do banco já se mantém traqueando. Aqui... A gente fez o vídeo, mas só para garantir que o restante ali de baixo...

**[09:41]** Porque a gente já tem o de thumb, né? Thumbhouse should not be new. Thumb should not be new também. Ok. Media should not be new. Cadê o trailer? Trailer should not be new. Então, beleza. Está tudo ali com should not be new. Beleza. Perfeito. Saiu o time. Bom, e perfeito. Então, esse aqui é o nosso teste. Nesse teste aqui a gente já testou thumb, banner, etc. Já com media e etc. Deu certinho, né? A gente corrigiu também o probleminha que a gente estava. E era referente a essas configurações aqui do relacionamento que não estavam 100% ok. Agora estão. E bom, é isso. E na próxima aula a gente parte então para testar esse cara aqui com os relacionamentos. O update dos relacionamentos igual a gente fez no insert ali.

**[10:28]** O último insert que a gente testou foi o insert com os relacionamentos. Que a gente testou o update com os relacionamentos também. E aí fechou o update. Beleza? Obrigadão por estar comigo mais uma aula. E até a próxima. Valeu. Abraço.

---

← [Testando o update com os value objects a entidades da agregação](../m17-videos-repository/f336-m17-a13-testando-o-update-com-os-value-objects-a.md) · [Implementando o Update com os relacionamentos](../m17-videos-repository/f336-m17-a15-implementando-o-update-com-os-relacionamentos.md) →
