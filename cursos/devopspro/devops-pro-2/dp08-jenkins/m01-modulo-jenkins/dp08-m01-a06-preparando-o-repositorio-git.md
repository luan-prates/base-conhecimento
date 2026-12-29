---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Jenkins"
modulo: "Módulo Jenkins"
aula: 6
titulo: "Preparando o repositório Git"
duracao: "07:07"
status: transcrita
conteudo_id: 212
video_id: "f384776e-3432-4a53-8e62-6a200752a73d"
temas: []
---

# Preparando o repositório Git

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Jenkins](../dp08-jenkins.md) › [Módulo Jenkins](dp08-m01-modulo-jenkins.md)

← [Conectando ao Kubernetes](../m01-modulo-jenkins/dp08-m01-a05-conectando-ao-kubernetes.md) · [Criando a Pipeline](../m01-modulo-jenkins/dp08-m01-a07-criando-a-pipeline.md) →

## Transcrição

**[00:00]** Agora que eu tenho meu Jenkins configurado com meu Cloud Provider conectando ao Kubernetes, eu preciso de um projeto de exemplo. Eu vou utilizar um projeto que tem no repositório Git do Kubedev, que é o PadLogo Catálogo. Vou fazer um fork aqui do projeto. Deixa eu colocar aqui na minha conta pessoal, Fabrício Veronese. Você pode fazer a mesma coisa. Está aqui, fazendo o fork do projeto beleza já criou então aqui eu tenho uma cópia exata do projeto vou copiar aqui a URL que ele gerou e vou fazer aqui um git clone pra minha pasta. Git clone, conector, já tá fazendo o clone lá pra mim, beleza. Tá aqui o meu projeto já clonado. Se eu olhar aqui, eu tenho o Docker já tá já tá aqui criado pra mim,ando multistage build é uma aplicação Aspnet Core e eu preciso adicionar os manifestos do Kubernetes. Pra isso eu vou adicionar aqui uma pasta K8S e vou criar aqui os meus diretórios de MongoDB, que é uma aplicação API que tem o MongoDB e vou criar também aqui a pasta API para colocar os meus manifestos. Vou criar o deployment.yaml, eu já tenho aqui o meu arquivo, não é nada diferente do que a gente já não fez.

**[01:47]** Aqui o MongoDB, com a imagem MongoDB e aqui as variáveis de ambiente utilizando a senha e o usuário. Aqui eu não estou me preocupando com o resource, mas mas é claro tem a boa prática de utilizar o resource eu tô fazendo aqui com um manifesto básico recomendo que você crie os seus manifestos de forma mais completa utilizando config map utilizando secret mas aqui essa configuração já atende tranquilamente. Vou criar agora o service. service.yml Aqui a mesma coisa, nada diferente do que a gente já não fez no curso.

**[02:36]** Deixa eu fechar. Aqui eu vou adicionar a mesma coisa para a minha API. deployment.yaml e aqui o meu service.yaml vou pegar aqui o do meu deployment mesma coisa, no caso eu botei o repositório Fabrício Verones API produto e agora o service eu vou pegar também do meu service aqui deixa eu colocar aqui também o type como word balance e gerar o ip para mim externo certo então aqui eu tenho os manifestos que eu vou utilizar no caso deixa eu testar aqui ver se tá tudo certo primeiro vou criar aqui a imagem do meu da minha pei deixa eu executar aqui o docker build então eu executo docker build menos ter Fabrício Veronc barra

**[04:26]** pede logo a API dockerfile com texto e vai criar para mim terminou vamos dar uma conferida Lá na minha conta do Docker Deixa eu abrir aqui Num browser Hub.docker Deixa eu logar aqui API produto. Aqui, versão teste.

**[05:12]** Já está aqui certinho. Foi o que eu acabei de fazer. Então, agora, eu vou executar aqui o meu deployment. Deixa eu até mudar aqui a tag está aqui versão teste e eu vou aplicar esse ctr aqui apply-f no k8s vou botar aqui o "-r", para ele aplicar recursivamente aplicou, pôr vctl, let pods está criando, vamos esperar ele criar Vamos aqui em getAll, fazer também o service. Aqui já criou para mim o IP externo, API no caso já está rodando, vamos fazer um teste aqui. a API no caso já está funcionando aqui sem problema então ok minha API funciona pode tá tudo certo

**[06:53]** deixou agora deletar esse cara pegar o comando anterior do apai do um limite que agora quem vai fazer isso é a minha pipeline

---

← [Conectando ao Kubernetes](../m01-modulo-jenkins/dp08-m01-a05-conectando-ao-kubernetes.md) · [Criando a Pipeline](../m01-modulo-jenkins/dp08-m01-a07-criando-a-pipeline.md) →
