---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain video"
aula: 33
titulo: "Criando os métodos de alteração de status da midia no agregado video"
duracao: "07:42"
status: transcrita
conteudo_id: 9610
video_id: "06ae04f9-a87b-40f5-8fa6-7ca93fc8d88b"
temas: []
---

# Criando os métodos de alteração de status da midia no agregado video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain video](f336-m15-domain-video.md)

← [Adicionando Trailer e Media ao agregado Video](../m15-domain-video/f336-m15-a32-adicionando-trailer-e-media-ao-agregado-video.md) · [Finalizando os métodos de alteração de status da midia no agregado video](../m15-domain-video/f336-m15-a34-finalizando-os-metodos-de-alteracao-de-status-da.md) →

## Transcrição

**[00:00]** Fala, pessoal. Seja muito bem-vindo, muito bem-vindo a mais uma aula. E, bom, nessa aula que a gente vai dar para o segmento, o que a gente vai fazer? Ali na nossa mídia, a gente colocou alguns métodos para alterar os status delas. Se a gente pegar aqui, mídia, a gente tem alguns métodos. Esses métodos são updateAsSentencedToEncode e updateAsEncoded. Porém, não é legal, se a gente jogar para o nosso useCase, acessar direto, essa entidade vai alterar o estado da entidade. O legal é que o useCase interaja com o agregado, e o agregado faz o que tiver que ser feito internamente. Então, a gente vai expor esses dois métodos lá no nosso agregado, beleza? E é isso que a gente vai fazer nessa aula aqui, ok? Bom, se der tempo, a gente faz os dois. Se der tempo só de uma, a gente faz uma agora e uma na próxima aula, mas bora lá. Vamos ver quanto tempo, mais ou menos, vai ficar. Se ficar um tempo legal, a gente faz os dois já nessa aula.

**[00:46]** Então, bom, vamos lá, puxar aqui o nosso teste, né? UnitTest, Domain, Entity, vamos pegar aqui a nossa entidade vídeo, vídeoTest, vamos voltar aqui, belezinha. Vou lá no último, que foi ali onde a gente já fez os testes com o Tracer, né? Vou pegar o do mídia aqui, que vai ser mais legal. Aqui vai ser updateAsSentencedToEncode, né? UpdateAsSentencedToEncode. Então, ok, peguei o vídeo, peguei uma URL válida de mídia. Aproveitei a mídia, então vou vir aqui no webdevideo.updateAsSentencedToEncode.

**[01:36]** E, bom, updateAsSentencedToEncode vai alterar o status, né? E eu preciso verificar o status depois, então. Aqui eu já posso vir direto aqui no mídia. Pipef, não, na verdade agora eu quero verificar o status. E aí eu venho aqui, mídiaStatus, mídiaStatus.processing, né? Que é quando eu envio, ok. Bom, aqui está dando erro, realmente, não tem esse cara ainda. Deixa eu só ver se já apareceu o teste aqui, belezinha. Cadê vídeo, vídeo, vídeo? O vídeo deve estar aqui. VídeoTeste, aqui o nosso teste. Mas não vai nem rodar, né? Vamos lá. Porque nem vai rodar, porque ainda não existe. Então vamos criar esse cara, updateAsSentencedToEncode. Vamos lá na nossa raiz de agregação vídeo.

**[02:24]** E aqui a gente puxa esse cara. Então aqui a gente pode colocar esse cara aqui mesmo. Vamos lá, criar um novo método aqui. Vai ter um public, void, a gente não precisa de retorno. UpdateAsSentencedToEncode. Esse cara aqui não precisa nem ter nenhum parâmetro, né? E o que eu farei? Vou lá no meu mídia.updateAsSentencedToEncode. Bom, apenas isso. E aqui ele vai reclamar, né? Falar que o mídia, né? Eu posso dar uma exclamação, por quê? Porque ele vai dar exception. Se ele chegar aqui e realmente o mídia não existir, ele vai acabar soltando um exception ali de mídia não existe, né? A gente poderia também soltar um DomainValidation aqui.

**[03:10]** Por exemplo. Talvez ficaria até melhor, né? Na verdade é o que a gente vai fazer, então. Vamos lá. É que na verdade a gente vai acabar fazendo esse cara. Mas não agora, né? Por enquanto vai ser só o mídia.updateAsSentencedToEncode. Vamos rodar o teste pra ver se roda belezinha. A gente não vai fazer agora o teste ali, né? Porque seria já o próximo teste que a gente teria que fazer, né? A gente não vai implementar nada além do teste ali pra justamente o teste passar. Belezinha. Então aqui deu tudo certo. Ele passou o teste. Vamos voltar lá e fazer esse outro teste que a gente acabou de falar. VideoTeste aqui. Vamos puxar novamente esse carinha, né?

**[04:01]** E aí, digamos aqui que o nosso updateAsSentencedToEncode shows when there is no mídia. Quando não tiver nenhuma mídia, né? Aí ele tem que dar uma exception. Ok? Vamos lá. E a diferença... opa! Deixa eu pegar ele aqui. A diferença agora, então, é que esse cara não vai ter mídia. Então eu vou vir aqui no nosso mídia e arrancar essa parte. UpdateMidia. Não vai ter mídia. Eu vou lá e chamo esse cara. Vou até jogar pra Action. Var Action igual Chamar esse cara, né?

**[04:51]** Sem inter... Sem inter mídia. E aqui eu vou verificar, então, a minha Action. Action por ponto, né? For Good True E aí a gente tem que dar uma exception aqui. Deixa eu só confirmar quais as exceptions que a gente tem que a gente poderia usar aqui. Uma exception. EntityValidationException. É, no fim, né? Faz sentido, né? Ser uma exceção de validação. Então pode ser esse cara mesmo. Eu posso soltar ele, então. Vou puxar ele aqui. É uma validação, né? Eu validei ali e estou chamando algo, né? Que não existe. Vou jogar aqui. EntityValidationException. E aqui, então, eu coloco WithMessage. WithMessage ThereIsNoMedia.

**[05:45]** Esse é o erro que eu espero. Vamos rodar esse cara para ver. Ele vai até dar uma exception, né? Só que não vai bater com o que a gente está esperando. Vamos lá. E se a gente vir aqui, ele até deu, né? ExpectExceptionTal. Mas, no fim, ele deu um NoReferenceException. Porque também daria certo, né? A gente poderia deixar até mais. Para ficar mais certinho, né? Para a gente pegar certinho o problema, a gente vai soltar esse cara. Então, aqui, IfMediaIsNull, eu vou lá e ctrl, new, EntityValidationException. Acho que é isso.

**[06:35]** Deixa eu confirmar, né? UsingDomainException. Isso mesmo. Vem aqui, então, e coloca, né? ThereIsNoMedia. E é esse o erro que a gente espera. Então, vamos voltar aqui. Executar. E, belezinha, passando. Então, a gente já fez a verificação, né? E a alteração de status, ok? E, bom, já deu aí quase 8 minutos de aula, né? Então, na próxima aula, a gente parte ali para fazer o nosso segundo carinha, né?

**[07:24]** E a gente fez o UpdateAsCancelEncode e o segundo carinha é depois que encoda, que é o UpdateEncoded. Então, bom, na próxima aula, a gente parte para o UpdateEncoded e já fecha essa parte aí das mídias, também, e depois parte para os relacionamentos, beleza? Muito obrigado por estar comigo em mais uma aula e até lá. Abração. Valeu!

---

← [Adicionando Trailer e Media ao agregado Video](../m15-domain-video/f336-m15-a32-adicionando-trailer-e-media-ao-agregado-video.md) · [Finalizando os métodos de alteração de status da midia no agregado video](../m15-domain-video/f336-m15-a34-finalizando-os-metodos-de-alteracao-de-status-da.md) →
