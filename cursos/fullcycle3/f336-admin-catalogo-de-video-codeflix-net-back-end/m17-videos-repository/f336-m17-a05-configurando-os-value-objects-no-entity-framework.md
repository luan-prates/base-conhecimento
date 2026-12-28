---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Vídeos - Repository"
aula: 5
titulo: "Configurando os Value Objects no Entity Framework"
duracao: "08:54"
status: transcrita
conteudo_id: 10290
video_id: "d99d722d-567a-41bd-8910-3a3bb4d2e82b"
temas: []
---

# Configurando os Value Objects no Entity Framework

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Vídeos - Repository](f336-m17-videos-repository.md)

← [Criando a estrutura base do VideoRepository](../m17-videos-repository/f336-m17-a04-criando-a-estrutura-base-do-videorepository.md) · [Teste dos relacionamentos do vídeo no insert do repositório de vídeo - Parte 1](../m17-videos-repository/f336-m17-a06-teste-dos-relacionamentos-do-video-no-insert-do.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Bom, na última aula a gente acertou, né? A gente fez aqui a estrutura base, a gente já está conseguindo rodar o teste. Na verdade os sets estão quebrando. E aí a gente chegou naquele ponto, né? Na verdade está quebrando tudo aqui, por quê? Porque no Streetable constructor was found for empty image, né? The following constructor had parameters that could not be bound to properties. Beleza, né? Erro ali no empty framers na hora de mapear e é o esperado mesmo. Por quê? Porque é um value object. E value object no empty framer que a gente tem que mapear de uma maneira. Que a gente vai fazer agora. Vamos lá então lá no nosso context aqui. Beleza, aqui no context já está aqui na nossa video configuration. Vamos lá nele.

**[00:46]** E aqui a gente tem properties, né? Video, description, a gente colocou, né? Algumas questões aqui, né? Máximo, mínimo. Também a gente colocaria aqui as questões de o que pode ser nulo, o que é obrigatório, o que a gente já tem que colocar. Então a gente já colocaria aqui questões que a gente não pode deixar que sejam nulos. Mas enfim, aqui isso dependeria muito ali do domínio, do contexto. Então vai ficar aqui atrás de vocês, né? Colocar ou não. Mas aí a parte dos value objects a gente vai acabar precisando, né? Então a gente vem aqui, pega o builder. E a gente vai ter o Alls1, né? Porque a gente tem um, tem uma thumb e a gente tem uma, tem um thumbhalf e tem um banner, né?

**[01:34]** Então a gente faz isso aqui. É, ele até aqui já entendeu como vai ser, né? Aí eu venho aqui, vídeo. Vídeo.thumb, a gente começa pela thumb. Aí vai ser mais ou menos igual o que ele já colocou, né? A gente pega a thumb e vai trabalhar a configuração da thumb específica, né? A gente pode vir aqui então e fazer o seguinte. O compiler já está preenchendo ali, mas vamos lá. A gente vem, pega a thumb, dá um ponto aqui. E aí a gente fala, né? Qual que vai ser a propriedade da thumb que é pra gente usar, né? Porque o value object normalmente, ele tem um valor, né? Ele é uma estrutura pra guardar um valor ali. A gente pode usar uma propriedade específica pra guardar, né?

**[02:19]** Ou às vezes, enfim, às vezes a gente precisa talvez guardar aquele caixa inteiro, mas aqui a gente vai precisar guardar somente na nossa thumb, né? O que a gente vai guardar no banco de dados mesmo é o caminho, né? A thumb toda ali, ela é uma abstração pro valor, né? Que é o path. Então vamos lá. A gente vai usar ela. Então eu venho aqui. Thumb. Na verdade, né? Aqui eu vou chamar de T. Poderia chamar de thumb, mas ficaria muito repetitivo. Thumb. Então, T.path, né? A gente tem um path lá que é parte do nosso image, né? A verdade é que eu poderia fazer o seguinte, né? Então. Passar mais. Image.

**[03:04]** E aqui o T.image. Thumb, né? Property, image, image.path. Beleza. Vídeo.thumb. Image.path. E aí eu posso colocar aqui o hasColumnName. Isso, exatamente isso aqui. Mas não precisa aqui porque a gente... Esse cara também. Isso, o que a gente precisa é isso. HasColumnName é só pra gente acertar o nome da tabela, porque senão ele vai pegar o nome ali da propriedade, né? Na verdade ele vai pegar o nome Thumb aqui, o nome da propriedade no nosso vídeo, no nosso agregado. Ah, mas aí eu quero que ele coloque como ThumbPath. E a gente vai ter também outros carinhas aí, né?

**[03:50]** A gente vai ter... Vamos lá. Vamos trazer aqui também. A gente também vai ter o ThumbHouse. ThumbHouse. E aí eu venho aqui. É, eu vou chamar de ThumbHouse pra ficar mais fácil, gente. ThumbHouse. ThumbHouse.property. Aí o image, image.path. Beleza. E aqui vai ser ThumbHousePath. A propriedade lá na tabela, né? O nome da coluna na tabela. E a gente tem o banner. Então vamos lá. Banner. E aqui a gente chama de... Banner. Belezinha. Vai ser image também. E aqui é BannerPath. BannerPath. Só que aqui o ThumbHouse, né? Acabou que... Aqui a gente poderia fazer o seguinte.

**[04:37]** ThumbHouse. Tá me ok, né? Beleza. Então aí os values estão ok, né? Vamos então... Só abrir aqui esse... E vamos rodar esse cara então. É, vamos ver se agora o teste passa. Vamos rodar... Ah, roda somente esse cara por enquanto. Vamos lá. Acho que ele vai dar mais um errinho de mapeamento, né? É só isso que a gente vê aqui, ó. TypeMediaRequiresPrimaryKey. E aí tem um pequeno problema, né? Que eu até havia tropeçado nele. Mas esqueci de corrigir aqui um pouquinho antes. Que lá na nossa Entity... Se a gente vier aqui na Media... A Media é uma Entity, né? Ela tá até aqui.

**[05:22]** Entity, etc. Só que a gente acabou não fazendo algo muito importante. Que é pôr aqui o pEntity, né? pEntity. Where the Entity. Colocar ela como... Implementando da Entity aí, né? Herdando da Entity. Mas, vamos lá no nosso teste então. Que a gente tem aqui em EntityVideo. Ela tá no nosso VideoTeste. Eu acho que a gente tem um MediaTeste também, né? UnityTeste, MediaTeste. E aqui no MediaTeste a gente tem um InstantShade que a gente acabou instanciando. E aí a gente pode trabalhar ela com a ID, né? A gente acabou não testando aqui, né? ID. Should. E aí ela vai gerar um ID randômico. Então, should not be default.

**[06:08]** Default. Eu quero que o ID não seja default. Poxa, cadê o ID? Eu não tenho ID. Não tem mesmo ainda, né? E é isso que a gente vai fazer aqui agora. Porque a hora que eu vim aqui colocar aquela... É uma implementação, né? Da abstrata em Entity. Só ver aqui se vai dar pra... Entities, a namespace, né? Vamos só ver como que está aqui a nossa... Seadwork. Entity. É, eu ia pegar uma que a gente tinha uma namespace porque a gente está dentro do Entity aqui. Então, bora lá, né? Fazer o reusing. Domain Seadwork. E aí chama esse cara de Seadwork. Na verdade eu acho que nem precisa, né?

**[06:53]** Eu acho que a gente conseguiria. Eu acho, né? Vamos ver aqui se a gente conseguiria. Seadwork. Entity. Ah, já conseguiria sim. Então, Seadwork.Entity, sabia? Já vai se achar, né? E vai herdar. E aí, aqui na Entity a gente já tem. Já tem o ID, já está gerando ele, né? A gente só precisa chamar o Base aqui. E é isso aí. Vamos ver aqui agora se agora ele para de reclamar. E aí o Entity Framework, né? Quando a gente colocou o nome ID, ele já identifica, né? Ele já insere que ali é a nossa chata primária. A gente não precisa nem de nenhuma marcação. Porque a gente está chamando de ID. Então, boa. Passou. E agora que a gente pega todos os nossos testes aqui.

**[07:39]** Opa. Vamos rodar todos os testes. E tudo passando também, né? Então, só essa questão aí, né? Do ValueObject. Como que a gente configura. Então, já fica aqui, né? Para vocês que os ValueObject a gente vai lá, né? Quando o ValueObject tem... Enfim, ele tem várias propriedades, ou vários métodos, etc. A gente precisa configurar, né? Por exemplo, se o meu ValueObject fosse CPF. Eu tinha que configurar que a propriedade aqui é o dígitos do CPF, algo assim. Para ele salvar e eu dar um nome para essa coluna. Ou eu posso deixar ele inferir o nome aqui. Pelo nome da propriedade também, né? Também funciona.

**[08:24]** Mas, enfim. Então, aqui são os ValueObjects. A gente configurou eles, né? A gente também configurou aqui o que a gente precisa ali, né? De constraints. Daria para configurar um pouco mais também, se fosse necessário. Mas é isso, então. E aqui, nessa aula, a gente só ajeitou ali os ValueObjects no Entity Framework. E é com o AllZone que a gente configura realmente para ele... Quando a gente tem um ValueObject na nossa entidade. Belezinha? Bom, obrigado por estar comigo mais uma aula. E até a próxima. Abraço. Valeu.

---

← [Criando a estrutura base do VideoRepository](../m17-videos-repository/f336-m17-a04-criando-a-estrutura-base-do-videorepository.md) · [Teste dos relacionamentos do vídeo no insert do repositório de vídeo - Parte 1](../m17-videos-repository/f336-m17-a06-teste-dos-relacionamentos-do-video-no-insert-do.md) →
