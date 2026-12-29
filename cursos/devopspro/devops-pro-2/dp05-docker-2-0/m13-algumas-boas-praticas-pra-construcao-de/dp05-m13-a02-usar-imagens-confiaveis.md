---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Algumas boas práticas pra construção de imagem"
aula: 2
titulo: "Usar imagens confiáveis"
duracao: "03:25"
status: transcrita
conteudo_id: 507
video_id: "170f5506-8706-4c79-8f27-ff72fafe22a1"
temas: []
---

# Usar imagens confiáveis

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Algumas boas práticas pra construção de imagem](dp05-m13-algumas-boas-praticas-pra-construcao-de.md)

← [Um processo por container](../m13-algumas-boas-praticas-pra-construcao-de/dp05-m13-a01-um-processo-por-container.md) · [Otimizar sempre a sua imagem](../m13-algumas-boas-praticas-pra-construcao-de/dp05-m13-a03-otimizar-sempre-a-sua-imagem.md) →

## Transcrição

**[00:00]** Um outro ponto muito importante em relação, principalmente, à execução e segurança do seu ambiente de containers é utilizar apenas imagens que são confiáveis. O que acontece? Toda vez que eu estou criando um container ou criando uma imagem para depois executar um container, eu vou utilizar uma imagem como base. E é muito comum alguns casos de utilização de imagens que não são confiáveis e ter ali algum código malicioso dentro dessa imagem para coletar informação, para minerar Bitcoin, aproveitar o seu ambiente de execução para minerar Bitcoin, coletar algum dado, enfim, código malicioso realmente. E se você executar um container com essa imagem, você está executando algo que vai comprometer a sua segurança.

**[00:47]** E se você utilizar essa imagem como base para criar outras imagens, pior ainda. Tudo vai ter esse código e aí, cara, o seu ambiente vai estar comprometido. Então, é importante você utilizar imagens oficiais ou imagens que você confia, que você conhece. Ah, Fabrício, mas eu vi ali um projeto open source ou de alguém ali no GitHub e tal, que tem lá no Docker Hub, posso utilizar? Cara, você pode correr o risco de ter ali algum código malicioso. Se for algum projeto open source conhecido, beleza, tem ali uma validação, verificar se é verificado ali no repositório do Docker Hub. Agora, se não estiver ali validado, se você tiver alguma suspeita, verifica no código do projeto. Pega o código fonte do projeto, analisa e cria você a sua imagem. eu já fiz isso algumas vezes em alguns projetos que eu putz olhei assim cara o namespace tava esquisito e tal não tava verificado e eu putz peguei o código analisei e criei eu mesmo a imagem e utilizo ali a imagem que eu criei certo então é importante você sempre entrar lá no docker hub e procurar a imagem como a gente viu aqui com o Ubuntu verificar se a imagem é oficial aqui no caso do Ubuntu é oficial ou então verificar se aqui em trusted content se a imagem é verificada na ver se tem aqui ó essa garantia de segurança que só vai aparecer deixa eu tirar aqui o Ubuntu para ele estar aqui opa deixa eu botar aqui sei lá é aqui tem o Neo4j tem aqui diversos aqui ó tem aqui ó tem o surflow

**[02:38]** ele não é oficial mas aqui ó é sponsored então cara é uma imagem confiável. Então, sempre que você verificar aqui e ver que está validado, cara, é uma imagem que você pode utilizar, é uma imagem segura. Então, utilize sempre imagens confiáveis para você não comprometer a execução de um container no seu ambiente ou a criação de imagens que também podem comprometer ali, porque você vai acabar criando containers baseados nelas. Aqui no caso da gente, eu estou utilizando a imagem do Ubuntu. Então, está tudo certo, é uma imagem oficial, não preciso fazer nenhuma alteração aqui. Mas, então, beleza, vamos para a próxima.

---

← [Um processo por container](../m13-algumas-boas-praticas-pra-construcao-de/dp05-m13-a01-um-processo-por-container.md) · [Otimizar sempre a sua imagem](../m13-algumas-boas-praticas-pra-construcao-de/dp05-m13-a03-otimizar-sempre-a-sua-imagem.md) →
