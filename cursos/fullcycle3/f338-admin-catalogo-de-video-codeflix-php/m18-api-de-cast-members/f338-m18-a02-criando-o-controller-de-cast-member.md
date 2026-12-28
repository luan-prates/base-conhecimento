---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Api de cast members"
aula: 2
titulo: "Criando-o-controller-de-cast-member"
duracao: "08:55"
status: parcial
conteudo_id: 8151
video_id: "e8788dff-5567-4be6-9c2b-ca69b5e58523"
temas: []
---

# Criando-o-controller-de-cast-member

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Api de cast members](f338-m18-api-de-cast-members.md)

← [Criando-os-testes-do-controller-de-cast-member](../m18-api-de-cast-members/f338-m18-a01-criando-os-testes-do-controller-de-cast-member.md) · [Fazendo-o-bind-da-interface-de-repositorio](../m18-api-de-cast-members/f338-m18-a03-fazendo-o-bind-da-interface-de-repositorio.md) →

## Transcrição

> A legenda da plataforma termina em 06:21 de 08:55. O restante está pendente.

**[00:00]** Continuando então, o que nós vamos fazer agora? Realmente implementar o nosso CastMemberController. Vou abri-lo aqui. O que eu pedi até agora. Controlar contra C. De novo. E agora que eu atualizo, vamos. Onde tiver Category, vou dar um entregar. E vou colocar CastMembers. Onde tiver Categories, CastMembers. Onde tiver Categories, minúsculos. Não tem nenhum minúsculo. Onde tiver Categories, eu vou colocar CastMembers. Vamos criar o nosso CastMemberResource.

**[00:49]** Pronto aqui, vou vir aqui no meu cache. Já pode dar erro. E vamos atacar os erros aqui, um por um. Ctrl J. Ctrl P, para fechar aqui ao lado. Já vem nesse cara aqui também. Alt Raise para True. Coloca a nossa regra de agradação. O Name, para agradar só o meu CastMember. O Name é obrigatório, Required. A quantidade mínima de caracteres eu vou deixar com 3.

**[01:37]** O máximo eu vou deixar com 255. O próximo, o Type. O Type que eu posso até utilizar é o UseCase lá. O nosso enum. Para verificar se ele está naquele array lá. Então, por exemplo, eu posso passar o Type aqui sendo Required. Int. E eu poderia verificar se ele está naquele array. Vou fazer aqui um Enroll. Int. Mas eu vou deixar sem. Depois a gente pensa aqui nessa validação. Beleza. Atualizei isso. Vou abrir aqui o nosso de Update.

**[02:25]** Passo para True também. Quando vai atualizar, precisa passar apenas o Name. O Type ali eu não vou obrigar. Aliás, eu vou deixar a mesma validação do Type aqui. Neste também. Então, eu vou deixar ele como Required. Para não ser de opcional. Mas se passar, precisa ser inteiro. Perfeito. E agora vamos nos Museus. Então, nós temos aqui o List of Guest Members. Que eu não encontrei esse sitio. Adapte aqui.

**[03:12]** Ficou errado os namespaces. Aqui é o List of Guest Members. Coloquei um List a mais. Cortei. Member, Guest Member. Ficou até errado. Onde a gente olhou, Guest Member. Aí tem um List. E o Input. É isto aqui. Agora sim. List. Perfeito.

**[03:59]** E ele não tem esse Total Page. Olha, acho que já até peguei um erro. Porque precisa ter esse Total Page sim. Ah, Total Page. Beleza. Vamos corrigir aqui. Vamos para o próximo erro. Retornando certinho. Retornando o nosso Presenter aqui. O Mera. Temos agora o nosso Guest Member. Wait. Input Show. Também está errado. É este aqui. O que eu preciso aqui? Agora ficou certo. Esperando aqui. O que eu faço é apenas um Name e o Type.

**[04:50]** É o momento de cadastrar. Member, Type. Se a gente pega Request, Type. E eu faço um Caching para Int. Já que eu espero inteiro. Deu certo. Faço o nosso Response certinho. Manda o tpCreated. Perfeito. Aqui não tem um erro. Aqui no Update também não tem um erro. Obviamente, como a gente já fez várias vezes. Por isso que eu estou fazendo desta forma aqui. E... Nem um erro. Pelo menos não no Guest Code. Agora vamos dar o teste aqui de novo. Ctrl Alt F. Falhou ainda. Olha, tem... Dois passaram e três falharam. Porém, por quê? Por quê? Por quê? Isso é uma desvantagem quando você copia.

**[05:43]** Porque tem muitos erros aqui. Fica até mais difícil de ler. O primeiro é aqui. Justamente nisso. Guest Member. Create Output to Array. Aqui. Eu acho que... Imagino que seja por causa deste cara aqui. Neste Resource. Deixa eu ver aqui. Aqui eu estou apoiando simplesmente o Output to Array. Se a gente olhar aqui o nossos outros. Veja que a gente aumenta o presente de erros aqui. Retorna os dados como eu quero. Deixa eu ver aqui então. Deixa eu ver o nosso Guest Member Resource. Aqui sim. Aqui também.

---

← [Criando-os-testes-do-controller-de-cast-member](../m18-api-de-cast-members/f338-m18-a01-criando-os-testes-do-controller-de-cast-member.md) · [Fazendo-o-bind-da-interface-de-repositorio](../m18-api-de-cast-members/f338-m18-a03-fazendo-o-bind-da-interface-de-repositorio.md) →
