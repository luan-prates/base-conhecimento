---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker Compose"
aula: 15
titulo: "****Include****"
duracao: "04:06"
status: transcrita
conteudo_id: 565
video_id: "d88b8bf9-d7e1-443a-9de7-3b8ce1d29cf9"
temas: []
---

# ****Include****

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker Compose](dp05-m22-docker-compose.md)

← [Merge](../m22-docker-compose/dp05-m22-a14-merge.md) · [Profiles](../m22-docker-compose/dp05-m22-a16-profiles.md) →

## Transcrição

**[00:00]** A última forma aqui de combinar arquivos de Compose é utilizando o Include. O Include, ele simplesmente inclui os serviços e os recursos que estão em um arquivo de Compose em outro. Mas você não precisa nomear o arquivo ou definir como base um outro serviço como faz no Extend. Ele simplesmente vai lá e inclui. Vou mostrar aqui porque fica muito mais fácil de visualizar eu vou pegar aqui o homolog vou remover esse cara vou vou deixar aqui como homolog mesmo ou melhor vou mudar aqui kubnews e vou colocar aqui na no kubnews.compose e aqui a de novo não tem que pegar aqui e colocar o serviços quase que eu faço cagada. Coloco aqui, dou uma inventada para ficar correto, beleza? Dessa forma. E como eu disse, o include, ele simplesmente inclui os serviços e os elementos de um outro compose no compose pai, no compose que eu quero executar. Então, eu venho aqui, quero incluir o kubenews e eu vou simplesmente colocar aqui, olha, eu quero include certo? E aí eu posso colocar aqui em cima, posso colocar aqui embaixo, não faz diferença. E aí, eu defino, eu quero aqui

**[01:42]** o kubenews ponto ponto compose opa eu defino eu quero aqui o cubnews.compose .yaml e ele vai pegar todo o conteúdo aqui do cubnews.compose.yaml e vai incluir aqui no nosso docker-compose. Se eu vir aqui e executar, ó, docker-compose-config, ele não achou qual? Kubinios. Ah, botei Kubinio. Beleza, vamos executar aqui de novo. Aqui, ó. Aí ele simplesmente incluiu. novo aqui ó aí simplesmente incluiu é diferente do extend que pega ali como base na o serviço em um outro arquivo mas você precisa declarar lá como um serve se colocar aqui um outro nome e estender certo e aqui você simplesmente vai incluir inclusive eulusive, eu posso vir aqui, ó, e colocar, né, um outro volume, né, vou botar aqui, sei lá, teste underscore vol, e aí ele vai incluir também. Eu não vou nem utilizar aqui, vou simplesmente botar aqui o config, né, e ele vai, ó, me mostrar aqui o uso do volume.

**[03:04]** Cadê aqui o meu outro volume. Cadê meu outro volume? Deixa eu colocar aqui o volume declarado. Faz certo que dá certo. Volumes. Vou botar aqui teste vol. E eu vou botar aqui sei lá no diretório teste também certo dessa forma aqui e aí executo config a aula tem que declarar o uso da parada senão não dá certo é certo que dá certo mas eu consigo não só declarar serviços, mas também consigo declarar volumes, networks, ele vai incluir tudo que está aqui no outro arquivo.

**[03:51]** Então, você tem essas três maneiras de trabalhar com composição de arquivos Compose, trabalhar com múltiplos arquivos Compose, e aí é só você escolher qual vai te atender melhor, se é o AppStand, se é o Merge ou se é o Include.

---

← [Merge](../m22-docker-compose/dp05-m22-a14-merge.md) · [Profiles](../m22-docker-compose/dp05-m22-a16-profiles.md) →
