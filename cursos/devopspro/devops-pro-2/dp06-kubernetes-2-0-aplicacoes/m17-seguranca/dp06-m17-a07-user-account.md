---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Segurança"
aula: 7
titulo: "User Account"
duracao: "03:56"
status: transcrita
conteudo_id: 858
video_id: "7db6de61-f21c-447c-9217-b2bd0838819f"
temas: []
---

# User Account

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Segurança](dp06-m17-seguranca.md)

← [Autenticação, Autorização e Admissão](../m17-seguranca/dp06-m17-a06-autenticacao-autorizacao-e-admissao.md) · [Service Account - Introdução](../m17-seguranca/dp06-m17-a08-service-account-introducao.md) →

## Transcrição

**[00:00]** Bom, então agora vamos entender como é que eu faço para criar um User Account. Como eu faço para criar um usuário dentro do Cluster Kubernetes. Primeira coisa, eu não vou abordar aqui a fundo, implementar como criar esse usuário, porque você vai ver isso em mais detalhes no Kubernetes Administração. Mas eu quero falar com você como é que funciona e como é que você faz para configurar o seu acesso ao Cluster Kubernetes. Bom, para você trabalhar aqui com a criação de usuário no Kubernetes, você vai ter que utilizar aqui dois elementos. Primeiro, você vai ter que ter aqui um par de chave, como se estivesse acessando um servidor via SSH. Então, você vai ter uma chave pública e uma chave privada. então você vai ter uma chave pública e uma chave privada e você vai ter aqui também o certificado certificado do kubernetes mas o kubernetes ele tem certificado tem você vai ver isso em mais detalhes no kubernetes da administração então é importante você saber que existe que você precisa desses dois porque você vai pegar a chave vai validar com certificado e vai conseguir ali criar um usuário dentro do cluster Kubernetes.

**[01:11]** Mais detalhes de como fazer isso no Kubernetes Administração, beleza? Bom, e aí o a chave privada é e também o certificado validado e aí você vai fazer o seguinte dentro do seu arquivo cubiconfig você vai ter que estruturar esse acesso na todo o acesso ao cruster kubernetes via linha de comando via kubectl é utilizando o kubiconfig, que nada mais é do que um arquivo em ema, onde eu tenho a configuração do Cluster Kubernetes, a configuração do usuário e o contexto que vai ser a combinação desses dois. O que a gente já viu ali, quando falamos sobre contexto, namespace, eu mostrei lá como trabalhar, inclusive, com kubiconfig para fazer esse chaveamento.

**[02:04]** Mas aqui vamos ver mais detalhes. mostrar para você treinar como trabalhar inclusive com kubiconfig para fazer esse chaveamento mas aqui vamos ver mais detalhes então aqui ó eu vou abrir o arquivo do kubiconfig que é o ponto kub né que é o diretório onde fica esse arquivo kub.config e se eu abrir aqui o arquivo como você vê é um arquivo yam amor onde eu tenho a informação aqui do meu cluster e aqui ó eu tenho certificado do meu cluster kubernetes aqui ó eu tenho o certificado do cluster eu tenho o endereço do server e eu tenho aqui também o nome dele e aqui embaixo eu tenho usuário você vê aqui ó eu tenho o nome do usuário que no caso aqui é o admin K3D K3S default então ou seja esse aqui é o usuário administrador e aqui eu tenho a chave do meu do meu par de chaves eu tenho também aqui o certificado então eu preciso dessas duas informações para poder acessar lá o meu Cluster Kubernetes.

**[03:05]** E é claro que eu vou ter o contexto onde eu configuro o Cluster Kubernetes que eu vou utilizar e o usuário aqui também, certo? E aqui definido o nome do meu contexto, o contexto que eu estou utilizando nesse momento aqui, no QHintContext. Então eu tenho aqui o nome do contexto, o nome do Custa Kubernetes do usuário e aqui o contexto que eu estou utilizando nesse momento. Certo? Bom, então, assim eu configuro o usuário. O que você precisa entender nesse momento? Simplesmente como você faz para criar o arquivo kubiconfig e quais são os elementos que formam ele. Como você vai fazer a criação de usuário. Novamente, Kubernetes administração. Mas até aqui, nesse momento, eu quero que você entenda exatamente isso, que é assim que é estruturado um user dentro do cluster Kubernetes.

---

← [Autenticação, Autorização e Admissão](../m17-seguranca/dp06-m17-a06-autenticacao-autorizacao-e-admissao.md) · [Service Account - Introdução](../m17-seguranca/dp06-m17-a08-service-account-introducao.md) →
