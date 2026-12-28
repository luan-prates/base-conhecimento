---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "GitOps"
modulo: "Na prática"
aula: 13
titulo: "Últimas dicas"
duracao: "04:56"
status: transcrita
conteudo_id: 9203
video_id: "b740e43e-c7e3-4913-89b8-3dc840a3b9d1"
temas: []
---

# Últimas dicas

[Full Cycle 3.0](../../00-full-cycle-3.md) › [GitOps](../f313-gitops.md) › [Na prática](f313-m02-na-pratica.md)

← [Fazendo RollBacks e visualizando Apps](../m02-na-pratica/f313-m02-a12-fazendo-rollbacks-e-visualizando-apps.md) · [Código-fonte](../m03-codigo-fonte/f313-m03-a01-codigo-fonte.md) →

## Transcrição

**[00:00]** Bom pessoal, o seguinte, uma outra coisa importantíssima que você vai precisar, sem dúvida alguma, vai ser o que? Configurar os seus repositórios aqui no Argo. Quando você está nas suas aplicações é uma coisa, mas essa aplicação que a gente utilizou, o repositório é público, mas o que vai acontecer? Você vai precisar de um repositório privado, provavelmente. Então para isso, o que você vai fazer? Você vai clicar aqui, vai em repositórios e você vai fazer a conexão do seu repositório, ou utilizando a aplicação do GitHub com autenticação, ou utilizando uma chave SSH.

**[00:52]** A chave SSH vai permitir que você tenha acesso a todos os seus repositórios, entendeu? Então isso aí vai te ajudar. Então a dica que eu dou aqui para você é, você vai precisar dos repositórios privados, então já está aqui, clicar em conectar, você entra com o ID, com a private key sua do GitHub, e daí taca o pau, beleza? Não tem muito o que fazer, é só você entrar lá e fazer essa instalação. Ou você pode fazer o que? Pegar a sua chave SSH. Então acredito que você já deva ter sua chave SSH configurada no GitHub, então você vai lá e cria uma outra chave, bota ali, configura nos seus repositórios, e aí você não vai ter mais problema para conseguir acessar a sua aplicação, legal?

**[01:50]** Então esse aí é uma outra dica que eu queria dar aqui para você conseguir trabalhar. Pessoal, obviamente, esse aqui não é um curso de Argo, mas eu quero trazer aqui para vocês as principais possibilidades que você vai ter. Então essa é uma possibilidade que é a mais real, que você vai precisar de repositórios privados. A outra coisa também aqui é o seguinte, que é a parte de clusters. Às vezes, você vai querer utilizar o Argo para administrar mais do que um cluster. Se você ver aqui, você vai perceber que ele tem um cluster, ou seja, o Argo está rodando no próprio cluster, mas existe sim a possibilidade de você trabalhar.

**[02:39]** A documentação do Argo, ela ajuda demais, porque ela traz alguns guias aqui, operators, tá vendo aqui? Então ele te ajuda a configurar o Argo para fazer o ingresso do seu cluster Kubernetes, ele consegue trabalhar com alta disponibilidade, então de forma geral, ele é bem simples de se trabalhar. O que eu quero trazer aqui para você é que você saiba as possibilidades, você consegue criar usuários, você consegue usar repositórios privados, você consegue utilizar mais clusters. De forma geral, é isso que você vai utilizar no dia a dia, porque no resto, você vai passar aqui nas aplicações, clica na aplicação, sincroniza e daí ele já manda ver aqui e consegue ver.

**[03:29]** Então assim galera, é uma super ferramenta, mas lembrando, o Argo não é a única ferramenta para você trabalhar com GitOps. A grande sacada do Argo, no final da história, é que você consegue ter uma interface para utilizar também. Muita gente não utiliza interface alguma, inclusive tem outras ferramentas de GitOps que você não precisa necessariamente de interface, ele já faz todo esse processo de sincronização e etc, automático, mas o mais importante de tudo é você conseguir entender esse fluxo, porque uma vez que você tem um agente, ele pega e faz a aplicação do que você quiser ali no seu cluster.

**[04:21]** Legal? Pessoal, acho que era isso que eu queria trazer aqui para vocês em relação a essa parte de GitOps. Obviamente, isso aqui não é um curso de infraestrutura, o Full Cycle não é um curso de infraestrutura, mas ele é um curso que quer mostrar possibilidades para você e eu acredito que, a partir de agora, você já tem uma grande possibilidade de mudar completamente o fluxo de entrega aí na sua empresa, beleza? Então, um grande abraço aí para você e até o nosso próximo módulo.

---

← [Fazendo RollBacks e visualizando Apps](../m02-na-pratica/f313-m02-a12-fazendo-rollbacks-e-visualizando-apps.md) · [Código-fonte](../m03-codigo-fonte/f313-m03-a01-codigo-fonte.md) →
