---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Fazendo um ambiente mais seguro"
aula: 9
titulo: "Trivy - Introdução"
duracao: "04:34"
status: transcrita
conteudo_id: 600
video_id: "be5f75aa-e0ab-4f45-a561-0d86475486b8"
temas: []
---

# Trivy - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Fazendo um ambiente mais seguro](dp05-m27-fazendo-um-ambiente-mais-seguro.md)

← [Docker Scout - Políticas](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a08-docker-scout-politicas.md) · [Trivy - Analise do Dockerfile](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a10-trivy-analise-do-dockerfile.md) →

## Conteúdo

```text
    Link sobre o Trivy:
    https://trivy.dev/
    https://aquasecurity.github.io/trivy/v0.48/docs/coverage/
    https://aquasecurity.github.io/trivy/v0.48/getting-started/installation/
```

## Transcrição

**[00:00]** Bom, agora eu quero falar com você sobre uma outra ferramenta aqui que é muito parecida com o Docker Scout. Na verdade, ele se complementa, porque tem aqui alguns recursos no Triv que não tem ali no Docker Scout, mas o Docker Scout tem o dashboard, faz um scan constante e tal. Mas eu sugiro que você analise os dois, ou talvez utilize os dois. E essa ferramenta aqui acabei falando o nome antes aí é o triv o triv ele é um projeto da aqua security ele é open source você pode utilizar aí é sem problema nenhum de licença não tem limitações mas ele não tem aqui uma ferramenta de dashboard como tem lá o docker scout ele não faz ali a varredura constantemente mas em compensação ele é muito mais abrangente porque ele não só faz o scan de imagens verifica lá os CVS também consegue montar o S boom né o inventário dos pacotes, consegue verificar vulnerabilidades da aplicação, mas ele também verifica sistemas de arquivo, código, se bem que o Docker Scout também fazia ali, mas ele também verifica repositório Git, infraestrutura como código, máquina virtual, cluster Kubernetes, então você vai utilizar ele além das suas imagens docker Você vai utilizar ele praticamente em todo o seu ecossistema E ele tem aqui um recurso que não tem no Docker Scout Que é a verificação de configuração Gerenciamento de credenciais

**[01:40]** Eu vou mostrar isso depois para vocês Mas como eu disse, ele é um projeto OpenSource, a documentação dele está aqui, o link vai estar aí embaixo na plataforma. E aqui você consegue ver um overview sobre ele, o que ele pode fazer, inclusive ele mostra as vulnerha com imagens de containers, com file system, com repositório Git, imagem, AWS, trabalha aqui verificando os pacotes do software e do sistema operacional, vulnerabilidades, configurações e problemas de configuração de infraestrutura como código, dados sensíveis, licença, é, ele é uma ferramenta muito completa e open source, gratuito, você pode utilizar aí à vontade.

**[02:31]** É importante você fazer aqui a instalação dele, seguir aqui o processo de instalação, ele tem aqui as suas actions, tem algumas integrações que são bem interessantes, faça a instalação dele aqui, ó. Na parte de instalação, é importante você fazer aqui a instalação dele. Eu aqui, no caso, já tenho ele aqui, ó. Instalado, pra poder utilizar. Opa! Eu aqui... Não, no caso, eu não tenho instalado. Vamos fazer aqui a instalação dele. Beleza, vamos lá. Aqui, ó. Eu vou fazer aqui a instalação dele. Beleza, vamos lá. Aqui, ó, eu vou fazer aqui a instalação dele. Vamos lá. Né? Beleza. Aqui não tem, mas agora vamos fazer, vamos ter aqui instalado. Vamos lá.

**[03:18]** Vem aqui. Beleza. Faço aqui, ó, o update. E depois eu vou fazer aqui o install certo é aqui no meu caso eu tô utilizando o sistema operacional Linux mas se você tiver utilizando é o macOS né você pode utilizar aqui o macOS pelo que eu vi aqui não tem para o Windows mas cara, você vai rodar esse cara numa pipeline ou você pode rodar ele também em container. Aqui, inclusive você pode utilizar ele como imagem de container. Então, isso não vai ser um problema. Agora sim, tenho ele aqui instalado. A gente pode ver aqui como trabalhar com ele. Eu aqui no caso, eu vou utilizar o projeto caótico, vou utilizar as imagens que eu já utilizei lá no Docker Scout, porque não faz sentido fazer as mesmas correções que eu tinha feito antes, mas a gente vai passar pelo passo a passo das correções, eu vou voltar aqui a imagem, eu só não vou ficar construindo ali e subindo novamente, mas a gente vai ver aqui passo a passo como trabalhar com eles aqui, analisando, utilizando todos os recursos vinculados ao Docker que o Triv fornece.

---

← [Docker Scout - Políticas](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a08-docker-scout-politicas.md) · [Trivy - Analise do Dockerfile](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a10-trivy-analise-do-dockerfile.md) →
