---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Namespaces e Service Accounts"
aula: 5
titulo: "ClusterRole"
duracao: "03:43"
status: transcrita
conteudo_id: 6993
video_id: "dd6a78ec-7c59-4ede-b15a-94ee8f0c70d3"
temas: []
---

# ClusterRole

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Namespaces e Service Accounts](f305-m11-namespaces-e-service-accounts.md)

← [Criando Service Account e Roles](../m11-namespaces-e-service-accounts/f305-m11-a04-criando-service-account-e-roles.md)

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora eu quero falar com você sobre um assunto importante e algumas diferenças sutis que a gente tem nos roles e nos roles binding aqui pra gente. O que acontece? Quando a gente fez essas configurações e a gente criou aqui o nosso role, server read e etc, esse camarada aqui, esse role o que ele está dando acesso pra gente? Ele está dando acesso a esses componentes baseados dentro do namespace que a gente estava colocando. Por quê? Porque o role vai trabalhar somente no namespace que você utiliza ali pro padrão. Agora, e se eu quisesse fazer isso em relação ao cluster como um todo? E se eu quisesse que em algum momento todo mundo que tivesse ali, por exemplo, no nosso service account server, pudesse listar o watch e get e também pegar todas as informações, os deployments, de todo o nosso cluster? Não somente ali do prod que ele está trabalhando. Como que eu conseguiria ampliar todo esse escopo ali pra gente? Então nesse caso a gente tem um outro tipo de role que a gente consegue fazer que isso acaba expandindo de forma geral pra todo o nosso cluster, legal? E não somente mais ali focado naquele namespace. Pra isso o objeto ele é similar mas ele é outro. Ao invés de a gente colocar role, a gente coloca cluster role, ok? Então essa permissão aqui, esse

**[01:40]** grupo de permissionamento que a gente está colocando, é agora em nível de cluster. E a mesma coisa aqui no role binding, eu coloco cluster role binding, legal? E aqui tem que ser cluster role again. Então o que acontece? Again, estou falando em inglês, sei lá porque. E agora quando eu dou um apply aqui nesse camarada pra gente, esse nível de permissão, ele começa a ser agora aplicado em nível de cluster. Agora por exemplo, se alguém acessar o nosso pod e tentar pegar quais são os pods que estão no namespace kube-system, esse cara vai conseguir porque a gente está utilizando agora cluster role. Então ele está dando acesso ao cluster de forma geral e não mais somente aquele namespace. Então esse tipo de coisa galera, é muito importante você entender pelo menos as diferenças. Nós como desenvolvedores de forma geral, a gente não precisa ir no detalhe no detalhe, mas pelo menos essas configurações básicas que visam segurança básica, se você perceber não é algo tão difícil, vale muito a pena você entender e como que você pode fazer. De forma geral, eu costumo trabalhar somente com role e com role binding aqui, porque eu estou focando na granularidade da minha aplicação que eu estou colocando no ar. Normalmente se você estiver querendo gerenciar o seu cluster de forma mais geral, que normalmente não é dev que faz atualmente, mas pode até ser, aí você pode trabalhar com cluster role e

**[03:20]** cluster role binding. Maravilha? Então era isso que eu queria passar pra você, espero que você tenha gostado do que você aprendeu até aqui e realmente eu acredito que esses conhecimentos vão poder te ajudar demais na sua carreira. Um grande abraço e até a próxima!

---

← [Criando Service Account e Roles](../m11-namespaces-e-service-accounts/f305-m11-a04-criando-service-account-e-roles.md)
