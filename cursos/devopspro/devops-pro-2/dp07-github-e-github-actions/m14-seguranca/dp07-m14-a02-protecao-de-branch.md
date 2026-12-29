---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Segurança"
aula: 2
titulo: "Proteção de Branch"
duracao: "07:12"
status: transcrita
conteudo_id: 946
video_id: "4eeee6b4-ca5f-45ac-9c03-712487c3b4dc"
temas: []
---

# Proteção de Branch

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Segurança](dp07-m14-seguranca.md)

← [Introdução](../m14-seguranca/dp07-m14-a01-introducao.md) · [Code Review](../m14-seguranca/dp07-m14-a03-code-review.md) →

## Transcrição

**[00:00]** Vamos lá então, a primeira coisa que eu quero mostrar aqui para você é a proteção a nível de branch, porque o que acontece, vamos pegar aqui esse cenário da branch main, se eu vir aqui e abrir o meu dessa alteração, ele vai aceitar. Eu consigo subir alteração de código direto na minha branch main. E como a gente já falou aqui antes sobre fluxo de desenvolvimento e gerenciamento de código com o git flow e o git hub flow, comitar direto na main não é uma boa prática. Eu estou pegando ali um código e estou colocando na minha branch principal.

**[00:55]** No caso do git flow, eu estou colocando o código direto no meu ambiente de produção, na minha branch que representa o ambiente de produção e no git workflow eu tô colocando código já no ambiente deployável não necessariamente a produção mas é um ambiente deployável então não é uma boa prática fazer commit ali direto na main isso daí você já deve saber agora como é que eu faço para bloquear o commit direto aqui na main? Como é que eu faço para que não seja feito um merge também direto aqui na minha branch main? Eu preciso proteger essa branch. Então, para isso, eu vou vir aqui no meu repositório de novo. Vou vir aqui em settings, certo? E vir aqui em branch.

**[01:42]** Então, eu vou selecionar aqui uma regra de proteção no caso eu vou trabalhar aqui com o modelo clássico de proteção certo e aqui eu vou definir qual vai ser o padrão do nome de branch que eu vou definir essa regra se eu colocar aqui por exemplo feature barra asterisco qualquer branch que tem aqui o início feature asterisco vai receber essas regras de proteção ou se eu colocar aqui por exemplo é developer vai acontecer a mesma coisa ou se eu trabalhar aqui com uma expressão regular ele vai trabalhar aqui com essa regra de proteção dependendo da regra da expressão regular o que bater ele vai cair certo então no caso aqui eu vou colocar a main mas poderia colocar aqui qualquer regra e a primeira regra aqui ó é a que a gente vai utilizar que é o seguinte é eu preciso ter um pull request antes de fazer merge nessa branch então isso aqui significa que antes de subir um código pra minha branch principal eu preciso sempre ter um pull request que é a solicitação de merge então fazendo merge direto não vai funcionar e também fazendo commit direto não vai funcionar, aqui no caso eu vou deixar desmarcado por enquanto que eu não vou querer aqui ninguém aprovando, mas eu posso vir aqui, criar essa regra e aí vamos testar o que vai acontecer, se eu vir aqui no código, vamos agora testar aqui né vou botar aqui novamente outro teste e aí beleza vou subir aqui novo não faço

**[03:35]** esses comentários né mas tudo bem se eu der um commit agora olha lá funciona porque eu implementei a regra mas o que que acontece tem uma outra opção aqui que eu vou voltar aqui embaixo que toda vez que um administrador do repositório ele tiver trabalhando ele passa essas regras de proteção no caso eu tenho que deixar isso aqui marcado para quê? Para que mesmo eu sendo administrador, essa regra seja aplicada. Então, se eu vir aqui, salvei. Agora, eu vou testar aqui de novo. Vou botar aqui, ó. Outro novo teste. Se eu tentar agora fazer aqui, dar um commit, teste, e tentar subir. Olha e dá erro então o que eu vou ter que fazer vou ter que criar uma nova brand certo eu vou botar aqui feature barra teste beleza e aí ele vai mudar aqui para a minha branch. Certo?

**[04:46]** Vamos lá. Aqui, ó. Aí eu vou ver aqui. Outro novo teste. Vamos lá. Adiciono. Novo. E aí eu faço o commit. O que vai acontecer? Como eu estou aqui na minha branch feature e teste, ela protegida beleza consegui agora se eu quiser pegar o conteúdo da minha feature test e colocar na main que que acontece eu tenho que criar um pull request que é justamente uma solicitação de merge ali na branch principal então aqui ó eu vou escolher a branch que vai ser aí o destino e aqui a branch de origem certo e aí eu vou botar aqui fazendo o merge sei lá fazendo aqui o merge certo e aí eu queria que o pull request e aí beleza ele vai verificar aqui né vai dizer que não tem nenhum conflito e tal beleza eu vou botar aqui o request merge pra ele já colocar tudo direto e no caso eu vou fazer aqui o merge direto confirm confirmar e aí, beleza, eu deleto a branch eu consigo fazer aqui, dessa forma quando eu tenho a proteção na minha branch ok? legal, isso aqui já me dá um nível de proteção interessante, eu não vou conseguir fazer o commit direto na minha branchman mas cara eu consegui vir aqui e fazer o pull request aprovar o pull request fazendo

**[06:34]** o merge direto e se só pessoas específicas poderiam fazer esse essa aprovação né ou melhor e se mas e se para eu conseguir fazer aqui esse mede eu tivesse que ter alguma aprovação no meu por request aqui seria muito interessante porque não seria simplesmente aí vir e colocar para fazer o merge na minha branch principal então no próximo vídeo vou mostrar como colocar níveis de proteção também exigindo revisão vamos ver agora

---

← [Introdução](../m14-seguranca/dp07-m14-a01-introducao.md) · [Code Review](../m14-seguranca/dp07-m14-a03-code-review.md) →
