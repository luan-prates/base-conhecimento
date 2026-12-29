---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker Compose"
aula: 2
titulo: "A evolução do docker compose"
duracao: "05:58"
status: transcrita
conteudo_id: 552
video_id: "552157ba-871c-4981-b449-bbed041f8052"
temas: []
---

# A evolução do docker compose

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker Compose](dp05-m22-docker-compose.md)

← [Introdução](../m22-docker-compose/dp05-m22-a01-introducao.md) · [Criação básica de um Docker Compose](../m22-docker-compose/dp05-m22-a03-criacao-basica-de-um-docker-compose.md) →

## Conteúdo

Página do projeto compose spec
 https://www.compose-spec.io/

## Transcrição

**[00:00]** Antes da gente começar a trabalhar com o Docker Compose, meter a mão na massa e criar os nossos containers, eu quero falar sobre as versões do Docker Compose. Porque o que acontece? O Docker Compose, inicialmente, ele não era um projeto da Docker. Ele era um projeto de uma outra empresa, um projeto escrito em Python, onde tinha ali as particularidades, o formato de arquivo, inclusive tinham as versões de Compose, versão 1, 2, 3. Quem já teve contato com o Docker Compose já deve ter visto essa parte de versionamento. E o que acontece? Em abril de 2022, a Docker adquiriu a empresa, na verdade eles adquiriram a empresa que criou o Compose antes, mas eles reescreveram o Compose para a versão 2, uma versão totalmente escrita em Go e que vem junto no projeto Docker.

**[00:56]** Quando você instala o Docker Engine, ele já vem com o Docker Compose também. Quem trabalhou ali com a versão 1 sabia que tinha que instalar ali o Compose de forma separada. Hoje você não precisa mais. E mudou um pouquinho ali a especificação do arquivo, mas, cara, de uma forma geral, a versão 1 é compatível com a versão 2. Tem algumas particularidades que aqui no decorrer do curso eu vou mostrar. Mas aqui no nosso curso de docker eu vou focar na versão 2 até porque desde junho de 2023 a versão 1 ela não tem mais atualizações ela vai ser totalmente descontinuada e substituída pela versão 2. Então é importante você começar a utilizar a versão 2 aqui do Docker Compose, que é a que nós vamos utilizar aqui no curso. Beleza, mas como é que você sabe se tem aí a versão 1 ou a versão 2?

**[01:56]** Se você instalou recentemente o Docker, atualizou aí o seu Docker Engine, o seu Docker Desktop Desktop você tem a versão 2 instalada já no seu ambiente mas é importante o seguinte o Docker Compose 2 ele é chamado ele é executado de uma outra forma mas como assim Fabrício é muito comum quando a gente vai utilizar o comando do forma docker-compose vai ser aqui o cli tradicional que é utilizado se você vir aqui ó docker-compose e colocar aqui o version você vai perceber que você utilizando dessa forma tá utilizando 1.29.2 ou seja você tá utilizando a versão 1.0, a versão que vai ser descontinuada.

**[02:47]** A versão 2, ela é executada dessa forma aqui, utilizando o comando docker compose, assim, separado, sem traço. Se eu vir aqui, version, está aqui, versão 2.1.21.0. Então, basicamente, é só você verificar aqui, executando o Docker Compose Version, e verificar se você tá com a versão 2.21, ou melhor, a 2 pra cima. Mas se você instalou aí recentemente o Docker Engine, o Docker Desktop, você tem essa versão 2.0, certo? É só você verificar aqui aqui é importante essa particularidade porque a gente vai aqui utilizar a versão 2 certo junto com a versão 2 do compose foi criado também o compose spec que é uma especificação para se desenvolver é com pose e gerenciamento de containers baseado em Compose.

**[03:46]** É um padrão aberto que a Docker criou e colocou aberto para a comunidade, para ser guiado pela comunidade. E essa especificação de Compose é adotada por diversas outras ferramentas. Se você verificar aqui no repositório do projeto onde tem toda a especificação de compouso falando o que que é um serve como é que se declara os contêineres todo padrão de formato do compouso como deve funcionar o compouso e ver mais aqui embaixo você vai perceber que várias ferramentas já utilizam esse cara. Deixa eu vir aqui mais embaixo para mostrar para você. Onde é que tem esse carinha? Deixa eu diminuir aqui um pouquinho o zoom. Deixa eu ver aqui em Compose Spec.

**[04:33]** Aqui embaixo no Readme, aqui ele explica sobre o projeto. Ah, está aqui. Diversas ferramentas hoje no mercado utilizam essa especificação do Compose, Compose Spec. A própria ferramenta Compose com K, que é utilizada para converter arquivo de Compose para manifesto do Kubernetes. Você tem aqui o NerdCTL, que é uma ferramenta SRI para interagir principalmente com container D. Já utiliza também essa especificação de Compose. O Octeto Stack, o docker cloud integration, o podman utiliza também essa especificação de compose e isso é irado por quê? Porque você utilizando o docker compose, especificando aqui tudo, essa stack de containers com esse padrão, você vai poder utilizar não só com o Docker Compose, mas também com o Compose no Podman, com o NerdCTL, vai poder converter ali para o Kubernetes com muito mais facilidade.

**[05:33]** Então, aqui o foco vai ser na versão 2, seguindo aqui o Compose spec, que é esse padrão aberto certo bom dito isso você verificando a versão do seu compouso vamos agora implementar o compouso aqui é pra criar a nossa solução em contêineres seguindo esse padrão de declaração de contêineres

---

← [Introdução](../m22-docker-compose/dp05-m22-a01-introducao.md) · [Criação básica de um Docker Compose](../m22-docker-compose/dp05-m22-a03-criacao-basica-de-um-docker-compose.md) →
