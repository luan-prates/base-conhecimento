---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "GitOps"
modulo: "Na prática"
aula: 6
titulo: "Criando manifesto Kubernetes"
duracao: "03:57"
status: transcrita
conteudo_id: 9196
video_id: "108a921d-d28c-412e-97b2-c702c8357454"
temas: []
---

# Criando manifesto Kubernetes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [GitOps](../f313-gitops.md) › [Na prática](f313-m02-na-pratica.md)

← [Criando e configurando repositório](../m02-na-pratica/f313-m02-a05-criando-e-configurando-repositorio.md) · [Iniciando com Kustomize](../m02-na-pratica/f313-m02-a07-iniciando-com-kustomize.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente conseguiu fazer o nosso processo funcionar até ele subir a nossa imagem, então a gente poderia dizer que isso é um CI, o CI ele iria rodar testes, fazer outras verificações até subir a imagem para a gente, agora o nosso processo de CD nós vamos utilizar o Kubernetes e para a gente utilizar o Kubernetes nós obviamente precisamos criar os manifestos do Kubernetes. Então a primeira coisa que eu vou fazer aqui, eu vou utilizar o Kubernetes aqui utilizando o Kind, deixa eu digitar aqui Kind para você ver o site do Kind, é esse cara aqui, legal? Então o que eu vou fazer agora aqui?

**[00:46]** Eu vou dar kind cluster create menos menos name é igual a githubsfc, o nome do nosso, opa eu chamei de github, githubsfc, vou dar um enter, eu acho que é create cluster, Kind create cluster, toda vez eu confundo uma cluster, beleza, enquanto ele cria o meu cluster eu vou criar uma pasta aqui para mim chamada de k8s de Kubernetes e essa pasta aqui nós vamos ter o quê? O nosso deployment do Kubernetes e nós vamos ter o nosso service do Kubernetes e obviamente o que eu estou fazendo agora aqui, eu já estou partindo do princípio que você já conhece o Kubernetes, nós temos o módulo de Kubernetes, então se você chegou aqui e depois, sem saber o Kubernetes, recomendo que você volte imediatamente, beleza?

**[01:48]** Deixa eu fechar esses arquivos aqui por enquanto e no deployment o que nós vamos precisar aqui no final das contas? Eu vou fazer o seguinte, eu vou colocar aqui deployment e eu vou chamar esse cara aqui de go server aqui para mim, legal? Vou tirar o resources aqui, não é o nosso intuito, vou colocar aqui a porta 8080, legal? E a nossa imagem aqui do meu Kubernetes, está vendo aqui, imagem, eu vou deixar como go server também. Wesley, mas por que você vai deixar como go server? Eu vou te explicar já já, tá? Eu sei que a imagem aqui a gente poderia colocar Wesley Williams barra GitOps, FC, dois pontos latest, é o mais correto, mas você vai entender o porquê que eu vou deixar como go server já já, fique tranquilo.

**[02:45]** Então esse é o nosso deployment do Kubernetes, legal? Então um deployment extremamente simples, um único pod somente para a gente brincar. Um outro cara aqui é o meu service, então a go server, traço o service, a minha pp é go server, a porta que a gente vai colocar aqui é a porta, vou deixar tudo 8080 vai, a porta 8080, legal? E prontinho, né? Então os manifestos do meu Kubernetes, eles estão aqui, bonitões aqui, para eu conseguir trabalhar, né? E você deve estar pensando agora aqui, Wesley, mas, ok, está criados os manifestos, mas por que que você está trabalhando com essa imagem aqui, com esse nome de imagem, com esse nome não, com a imagem se chamada go server, se a imagem não é essa, tá?

**[03:50]** Então eu quero mostrar isso para você no nosso próximo vídeo, então vamos lá.

---

← [Criando e configurando repositório](../m02-na-pratica/f313-m02-a05-criando-e-configurando-repositorio.md) · [Iniciando com Kustomize](../m02-na-pratica/f313-m02-a07-iniciando-com-kustomize.md) →
