---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Objetos de configuração"
aula: 2
titulo: "Utilizando variáveis de ambiente"
duracao: "05:56"
status: transcrita
conteudo_id: 6861
video_id: "a101fbe6-1059-4961-bb8a-8449c46812ef"
temas: []
---

# Utilizando variáveis de ambiente

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Objetos de configuração](f305-m05-objetos-de-configuracao.md)

← [Entendendo objetos de configuração](../m05-objetos-de-configuracao/f305-m05-a01-entendendo-objetos-de-configuracao.md) · [Variáveis de ambiente com ConfigMap](../m05-objetos-de-configuracao/f305-m05-a03-variaveis-de-ambiente-com-configmap.md) →

## Transcrição

**[00:00]** Vamos lá então pessoal, um dos primeiros pontos que eu quero falar aqui com vocês em relação à parte de variáveis de ambiente. Nós utilizamos hoje em dia variáveis de ambiente para tudo nas nossas aplicações e eu quero mostrar aqui pra você como que você consegue trabalhar com variáveis de ambiente configurando no kubernetes para que a nossa aplicação consiga acessar. Então vamos lá. Primeira coisa que eu quero fazer aqui é fazer uma mudança meio que de leve aqui na minha aplicação. Na realidade o que eu quero fazer vai ser o seguinte, nesse hello eu vou adicionar aqui uma variável de ambiente chamada name, eu vou colocar os getenv aqui do gol e eu vou falar aqui name e aqui também eu vou colocar age, que é a idade, getenv e eu vou colocar aqui age, por exemplo. E agora aqui eu vou até mudar para ficar um pouco mais fácil, vou colocar assim fmt.f printf e eu vou colocar que é meu writer e agora que eu vou colocar o seguinte hello I am Wesley, então esse s aqui vai trocar, I am 36 years old, legal?

**[01:33]** E agora eu vou colocar aqui name e age aqui. Maravilha? Então com isso aqui eu estou fazendo a minha aplicação em golang acessar essa minha variável de ambiente e imprimir esse resultado pra mim quando eu acessar a minha aplicação. Agora pra gente não perder o costume nós vamos gerar o build desse camarada aqui, então vamos lá, docker build-t Wesley Williams barra, como que era o nome que a gente estava usando, build aqui, hello gol vou colocar aqui pra gente v4, beleza? Então vamos gerar esse camarada aqui, ele vai gerar aqui nosso cara e agora eu vou subir essa imagem, docker push, esse cara aqui, ele está subindo essa nossa imagem, estou muito feliz, estou muito contente e agora que a minha imagem está no ar eu vou fazer alguma coisinha aqui bem simples pra você se ligar, ok? Então a primeira coisa que eu posso fazer para trabalhar com variáveis de ambiente aqui vai ser basicamente, deixa eu mudar isso aqui pra uma réplica só tá pessoal, pra não ficar criando dez réplicas não tem sentido principalmente nesse caso pra gente aprender e ser um pouco mais didático e tudo mais. Então agora aqui o que eu vou fazer basicamente eu vou colocar na linha aqui do name, do image e etc, um env aqui e

**[03:17]** agora nesse env eu vou colocar o seguinte, olha, eu vou falar assim pra esse camarada, acho que vai ficar mais fácil, vou colocar name, dois pontos, name e aqui eu vou colocar um value, eu vou falar que é Wesley e aqui eu vou colocar name, age e aqui o value eu vou colocar 36. Maravilha? Então tem o name e o age, esse cara aqui, name e age, ok? Então agora aqui a versão v4 aqui pra gente, então vamos lá, eu vou docker, docker não, kubectl apply-f k8s deployment.yaml deixa ele aplicar, aplicou esse camarada aqui pra gente. Agora uma das coisas que a gente vai precisar fazer é fazer aquela configuração de porta né, pra que nós possamos acessar a url aqui e ver se está tudo funcionando.

**[04:36]** Então vamos lá, é port forward, aqui nove mil, aqui oito mil com beleza, então vou acessar, está encaminhando a porta já aqui pra mim, vou cair aqui, vamos lá, nove mil e será que vai funcionar meu povo? Vamos lá, olha só, deixa eu aumentar o zoom aqui somente pra ficar claro. Hello, I'm Wesley, I'm 36. Perfeito, funcionou, então essa foi a nossa primeira experiência aí pra que nós pudéssemos trabalhar com variável de ambiente. Então deu pra perceber que não tem nada de tão difícil na realidade, é até fácil demais, você só coloca as variáveis de ambiente e está tudo ok.

**[05:27]** Obviamente que tem muito mais coisa por aí, inclusive aqui nesse nosso capítulo a gente vai ver, então aguarde os próximos vídeos que isso aqui só foi a tip do iceberg, só foi a pontinha do iceberg, porque a gente vai melhorar essas implementações pra ficar tudo um pouquinho mais organizado. Fechou? Então bora, porque tem mais coisa pra gente ver.

---

← [Entendendo objetos de configuração](../m05-objetos-de-configuracao/f305-m05-a01-entendendo-objetos-de-configuracao.md) · [Variáveis de ambiente com ConfigMap](../m05-objetos-de-configuracao/f305-m05-a03-variaveis-de-ambiente-com-configmap.md) →
