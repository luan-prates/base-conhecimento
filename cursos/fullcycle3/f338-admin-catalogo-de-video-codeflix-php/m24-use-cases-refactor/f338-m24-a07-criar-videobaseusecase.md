---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Use Cases Refactor"
aula: 7
titulo: "Criar videobaseusecase"
duracao: "06:33"
status: transcrita
conteudo_id: 8582
video_id: "4fef0fa8-903b-4f74-b061-20fe168217f1"
temas: []
---

# Criar videobaseusecase

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Use Cases Refactor](f338-m24-use-cases-refactor.md)

← [Usando o builder no use case](../m24-use-cases-refactor/f338-m24-a06-usando-o-builder-no-use-case.md) · [Mover builder para a camada de domínio](../m24-use-cases-refactor/f338-m24-a08-mover-builder-para-a-camada-de-dominio.md) →

## Transcrição

**[00:00]** Agora já pensando no próximo passo do nosso projeto, que é justamente nos outros Use Cases que a gente vai ter. Que o procedimento vai ser, por exemplo, basicamente o mesmo. Por exemplo, em todos os Use Cases, eu vou injetar no nosso consultório de vídeo, eu vou injetar o Transaction, eu vou injetar o Firestore, eventualmente um ou outro não, mas no geral sim, eu vou ter o mesmo procedimento. Porque mesmo que eu não tenha imagem, ou seja, não passe a mídia para fazer upload, seja a mídia do vídeo, seja o banner, seja o trailer, etc. A nossa lógica que a gente fez aqui, mesmo não passando esses valores, ela está tudo ok. Ou seja, ela não depende desses valores para trabalhar com isso. Então, foi uma dinâmica bem interessante. Então, como eu vou precisar trabalhar com esse mesmo procedimento em todos os Use Cases, o que a gente pode fazer?

**[00:45]** Eu vou criar um Use Case Base, e tudo aquilo que eu posso aproveitar, eu vou jogar para lá. Mas lembra bem, a gente tem a repetição necessária e a repetição acidental. Eu só vou repetir aquilo que eu realmente não tenho perigo de alterar. Então, a partir do momento que eu precisar colocar um if para ter um comportamento para um Use Case, e ter um comportamento para outro Use Case, esquece, está errado. Porque você já quebra os princípios do software. Então, pensando nisso, ou seja, tudo aquilo que a gente pode reaproveitar em todos os Use Cases, sem medo algum, eu vou jogar para um Use Case Base. Então, um Use Case Base de vídeo. Então, aqui na raiz de vídeo, eu vou criar um Use Case com esse nome, só que com o prefixo Base. Vou chamar aqui de BaseVideoUseCase.

**[01:44]** E o nome dele vai ser BaseVideoUseCase. O nome está ótimo. Hoje eu vou deixá-la como uma classe abstrata, para não criar a instância dela. Ela só pode ser estendida e nunca instanciada. E beleza. Então, nós temos a nossa classe abstrata BaseVideoUseCase. O construtor, inclusive esse Viewer, tudo aquilo que eu posso jogar lá para o nosso Base. Então, eu vou dar um Ctrl X aqui, sem medo. Joga isso para o nosso Base. Tem que importar esses caras agora. Importar um a um. O Viewer. Importar aqui o Video Postal Interface. O Transaction. O Firestore Interface.

**[02:34]** O nosso Video Event Manager. E esse cara daqui. Deixa eu só importar ele dessa forma aqui. Assim. Vai reduzir um pouco. Deixa eu dar uma organizada nesses importes. Beleza. Deixa eu dar uma organizada aqui nesses importes. Então o construtor joga aqui para o nosso Base. Porque esse mesmo construtor, ou seja, essa mesma independência que eu estou detectando aqui, eu preciso dela nos outros UseCases também. Então, eu estou tranquilo. Vamos remover aqui. Esse aqui é bem particular, porque tem um Detail de Entrada e um Detail de Saída que é específico desse UseCase.

**[03:26]** Então, aqui está ok. Aqui está o Output. Deixa eu já corrigir isso aqui. Output é bravo. Beleza. Essas Validações de ID. Eu vou precisar de uma nos outros UseCases também. Então eu posso mover para lá. A parte de Validate all IDs também eu posso mover para lá. O Stored Files também. E Estored Files também. Resumindo tudo. Vou deixar aqui apenas o metasec, que é bem particular desse UseCase. E o Output, que é a saída desse UseCase. Tudo o que ele quer aproveitar vai para cá. Tem que deixar esses metas protegidos. Nunca privados. Se tiver algum privado vai dar erro. Esse aqui já vai dar erro. Apesar que o Stored Files só utiliza ele internamente aqui. Então está ok. Mas eu vou deixá-lo como protegido.

**[04:14]** Se eventualmente eu precisar utilizar ele na classe de baixo, eu utilizo. Beleza. E agora é que eu faço os importes. Vamos importar aqui o nosso enano. Medir status. Status. Video Create Event. Vamos importá-lo aqui. Ainda tem mais o erro lá embaixo. Para o nosso Platform exception. Perfeito. Então a gente criou o nosso Base. Com tudo aquilo que eu posso, não só posso, mas que eu vou realmente utilizar nos outros UseCases. Aqui está ok. Está ok. Nosso Passaporte está ok. Então aqui eu valido os IDs. A gente vai deixar o ID só valido depois que eu recebo o nosso Input.

**[05:00]** Ou seja, por isso que eu tenho que validar ele aqui. Não tem como fugir. Crio a nossa entidade. Insiro ela no banco. Armazeno os arquivos. Atualizo no banco as informações dos arquivos. Deu tudo certo. Não gerou não a exception. Faço o commit. Então é o nosso TTO de saída. Deu erro. Faz um rollback. E lança a exception. Olha que maravilha esse nosso UseCase. Veio esse enxuto e isso aqui facilitou também os outros. Agora eu vou remover tudo aquilo que eu não estou utilizando aqui. E a gente vai dar o nosso teste para ver se não quebrou nada. Tudo isso até aqui. Até os inputs com mais enxutos.

**[05:46]** Tem o erro. Beleza. Faço um passo para não desrespeitar as PSRs do PHP. E vamos só dar os testes. E ver se não quebrou nada. Ó, quebrou uma coisinha ali. UseCase aqui está dando um erro. Conta do Name Repositor. Ah sim, óbvio né. Na verdade está na série de erros. Eu criei o nosso BaseBD UseCase, mas não utilizei ele. Tem que estender. Porque a parte 1 é para estender. Ele vai dar o construtor. BaseBD UseCase. Feito. Vou tocar ele de novo. De novo. E voilá, passou.

**[06:33]** Maravilha.

---

← [Usando o builder no use case](../m24-use-cases-refactor/f338-m24-a06-usando-o-builder-no-use-case.md) · [Mover builder para a camada de domínio](../m24-use-cases-refactor/f338-m24-a08-mover-builder-para-a-camada-de-dominio.md) →
