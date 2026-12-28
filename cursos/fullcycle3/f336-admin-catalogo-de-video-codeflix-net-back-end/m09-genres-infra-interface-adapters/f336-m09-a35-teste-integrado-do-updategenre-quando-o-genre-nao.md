---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 35
titulo: "Teste integrado do UpdateGenre quando o genre não existe"
duracao: "04:36"
status: transcrita
conteudo_id: 8606
video_id: "438a45f6-2e5f-435f-be31-ed2eff52f87c"
temas: []
---

# Teste integrado do UpdateGenre quando o genre não existe

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Teste integrado UpdateGenre gerar exception quando id de categoria inválido](../m09-genres-infra-interface-adapters/f336-m09-a34-teste-integrado-updategenre-gerar-exception.md) · [Teste integrado verificando o parâmetro CategoryIds opcional do input do UpdateGenre.mp4](../m09-genres-infra-interface-adapters/f336-m09-a36-teste-integrado-verificando-o-parametro.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Nesta aula a gente vai fazer o teste do UpdateGemera, o próximo teste, que é um UpdateGemera quando o Gemera não existe, ele tem que dar uma exception também. Então esse é um outro teste que a gente vai fazer. Vamos só pegar esse cara aqui, então, duplicar ele para fazer esse teste. Vamos lá... Na verdade, eu vou pegar o nosso primeiro teste, porque ele não envolve relacionamento, então tem bem menos coisas e é melhor. Vamos pegar esse cara... Beleza, vamos lá... Ok... Volto aqui... UpdateGemera... shows when not found... Ok... Dá exception quando não é encontrado, né? Perfeito! Então o que eu farei aqui? Eu tenho um TargetGemera, mas na verdade eu não vou ter mais esse TargetGemera, vou deixar como está ali.

**[00:50]** E aqui, perto do nosso input, o que eu farei vai ser esse cara aqui, eu vou colocar um Turbo aqui, já não importa muito, né? E aqui, eu vou colocar um Guide, né? Mais um RandomGuide... RandomGuide... Que vai ser igual a Guide.NewGuide Ok... Então aqui eu coloco o nosso RandomGuide em vez desse cara. Então, esse carinha aqui, eu transformo ele em um aspect também, né? Esse carinha aqui vai ser, na verdade, Func... Task... Na verdade, eu pedi isso não, né? GenreModuleOutput Output...

**[01:36]** GenreModuleOutput... Beleza... Ops... Vai estar Action, e a Action vai ser igual isso aqui, esse carinha vai ser Async, né? Async, então... E... Bom, é pra ser isso mesmo. Só pegar aqui, então fazer isso aqui... Fazer aqui pra melhorar um pouquinho a leitura... Beleza... E aqui, a gente só vai verificar, né? Essa Action, ela tem que dar uma Exception. Ah, inclusive, né? Aqui eu dei um Await, beleza. Era só pra verificar se eu tinha feito o Await. Await, né? Nossa Action... Func... Choose... ChooseAsync... E aí, ela tem que dar um Async... O quê?

**[02:22]** NotFoundException... Ok... NotFoundException, mas não pegou. Mas vamos continuar aqui, porque talvez... WithMessage... E aqui eu passo a Message, e belezinha. Na verdade, parece que já tá. Então, por isso que não pegou, porque eu ainda não tinha escrito tudo. Beleza, tem que dar um NotFoundException, né? E aqui, tem que falar... Genre... É o ID do Genre... Opa, na verdade... Isso, né? Genre... Aí, aqui... Nosso GenreID, na verdade, nosso Random... RandomID, né? Random... Que quer dizer? Nosso Random... RandomID...

**[03:08]** Beleza... NotFound... NotFound... Ok, vamos ver se... É isso mesmo que vai acontecer... Esse aqui, o NotFound, vamos ver... Vou dar ele... Opa... TheNameRandom... RandomID... Ok, acho que agora tá tudo certinho, vamos olhar esse cara. Vamos lá, ver se ele tá vendo o Exception certinho... E... Deu o Exception que a gente esperava, de fato, né? Quando não encontrar, belezinha... Vamos só dar todos aqui, só pra ver se tá tudo certinho... E bom, então, ok, agora também a gente tá dando esse Exception também quando ele não encontrar, todos aqui continuam rodando...

**[03:56]** E, belezinha... Só falta aí, na próxima aula, a gente vai fazer um novo teste, né? Um novo teste de integração, aí, desse nosso apelido de Genre, que vai ser... Quando eu não passar CategoryIds, eu quero que ele não altere nada, né? Se eu passo NULL no meu parâmetro, no meu input, eu quero que ele deixe os CategoryIds, os relacionamentos, igual estavam antes, não altere nada. E, também, se eu passo uma lista vazia, aí eu quero que ele zere tudo. Então, na nossa próxima aula, a gente vai fazer esses dois testes aí, só pra gente encerrar o nosso apelido de Genre, beleza? Bom, muito obrigado por estar comigo mais uma aula, e até a próxima, hein? Valeu!

---

← [Teste integrado UpdateGenre gerar exception quando id de categoria inválido](../m09-genres-infra-interface-adapters/f336-m09-a34-teste-integrado-updategenre-gerar-exception.md) · [Teste integrado verificando o parâmetro CategoryIds opcional do input do UpdateGenre.mp4](../m09-genres-infra-interface-adapters/f336-m09-a36-teste-integrado-verificando-o-parametro.md) →
