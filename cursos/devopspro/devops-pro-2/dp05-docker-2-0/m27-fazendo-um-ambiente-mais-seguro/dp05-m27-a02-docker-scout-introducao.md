---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Fazendo um ambiente mais seguro"
aula: 2
titulo: "Docker Scout - Introdução"
duracao: "06:27"
status: transcrita
conteudo_id: 593
video_id: "7cd6400f-4749-4040-8cbe-fe2ced42a6c0"
temas: []
---

# Docker Scout - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Fazendo um ambiente mais seguro](dp05-m27-fazendo-um-ambiente-mais-seguro.md)

← [Introdução](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a01-introducao.md) · [Docker Scout - Verificação Simples de Imagem](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a03-docker-scout-verificacao-simples-de-imagem.md) →

## Conteúdo

```text
    Links sobre o Docker Scout:
    https://www.docker.com/products/docker-scout/
    https://docs.docker.com/scout/integrations/
    https://github.com/docker/scout-cli
```

## Transcrição

**[00:00]** Quando nós falamos em verificar a vulnerabilidade, verificar a qualidade do nosso software, da nossa imagem de containers, é claro que nós vamos utilizar algumas ferramentas para isso. Eu vou apresentar aqui para você, no curso, duas ferramentas que são muito utilizadas no mercado. Começando pelo Docker Scout. O Docker Scout é a ferramenta criada pela docker, é relativamente novo, certo? Mas além dele ser da própria docker e integrar ali perfeitamente com o docker hub e também outros serviços de repositórios de imagem, ele não só verifica a qualidade da imagem, se tem alguma vulnerabilidade, não é só um scan de vulnerabilidade de imagens docker, ele cuida de toda a cadeia de construção de software da sua empresa, da sua organização, porque além dele verificar as vulnerabilidades constantemente, isso é muito importante, ele está sempre verificando ali as vulnerabilidades de cada imagem, ele também faz um inventário dos pacotes que você tem em todas as suas imagens, em todos os seus softwares.

**[01:15]** É o que a gente chama de Software Build of Materials. Ele nada mais é do que um inventário de todos os pacotes que você utiliza em todas as suas imagens e no seu software. Isso tudo, cara, ele mostra com gráficos irados. Você consegue inserir políticas de segurança, verificar se as políticas de segurança estão em conformidade e você consegue fazer justamente toda essa gestão na cadeia de entrega dos seus softwares. A princípio, o primeiro start inicial do Docker Scout é gratuito, tem uma camada gratuita onde você consegue verificar imagens locais de forma ilimitada via linha de comando, que eu vou mostrar aqui pra você, e remotamente utilizando o dashboard deles, você pode utilizar três repositórios.

**[02:10]** Ou seja, você pode ter três projetos sendo verificados constantemente em relação à vulnerabilidade, a todo esse cuidado na cadeia de suprimento, na entrega do software. E aí você consegue, depois, utilizando planos anuais ou mensais, aumentar aqui esse número. Você pode ter aqui 9 dólares por mês para cada repositório remoto e aqui você tem um Scout Business, um Plano Aqui Business, que você consegue aumentar isso aí, aí tem que entrar lá em contato com eles, certo? Porque aí o valor é diferenciado. Mas, cara, esse valor, eu garanto para você, cara, esse valor aqui de 9 dólares por mês, quando a gente fala em segurança, em análise de vulnerabilidade, em correção de problemas no seu software, nas suas imagens, olha, vou te falar, isso aqui sai barato, porque é muito mais barato do que você tomar uma invasão, uma indisponibilidade da sua aplicação, porque isso vai custar muito mais, chegando aí, putz, milhares ou talvez até milhões de reais, né?

**[03:24]** Então, vale a pena você investir nesse tipo de ferramenta, certo? Como eu disse, ele vai verificar as vulnerabilidades, vai fazer um inventário para você do que você tem em relação a pacotes e dependências, mas não é só isso. Você tem as políticas também e também, além disso, você tem integração com diversos outros softwares. Você consegue integrar com o Artifactory, você consegue integrar com o Artifactory, você consegue integrar com o Amazon Elastic Container Hash, você consegue integrar com o Azure Container Hash, esse cara aqui, no momento que eu estou gravando, está em beta. E, além disso, você também tem aqui as ferramentas de integração contínua. Então, você consegue colocar o docker scout na sua pipeline para você verificar se tem alguma vulnerabilidade e se tiver brother esse cara nem passa você nem vai dar andamento ali na entrada do seu software cara olha o nível de qualidade que você consegue ter utilizando o docker scout além disso você consegue integrar com o sysdig que é uma ferramenta de monitoramento, e também com análise de código com o Sonar Cube. Como eu disse, o Docker Scout é uma ferramenta relativamente recente, foi anunciado esse ano, eu estou gravando aqui em 2023, então, cara, eu tenho certeza que a ferramenta vai evoluir muito, mas, cara, você já consegue fazer muita coisa, você já consegue garantir na prática, é importante você ter o CLI, o CLI do Docker Scout no seu ambiente.

**[05:11]** O Docker Scout é um plugin que você vai instalar para trabalhar junto com o Docker. Para fazer a instalação dele, você vai utilizar aqui o projeto Scout CLI e aqui você consegue fazer a integração a instalação aqui do plugin e fazer a integração aqui embaixo cadê deixa eu ver aqui para nada deixa eu ver aqui a parte de instalação cadê aí deixa eu ver se eu passei aqui aqui Aqui, ó. Passei direto. Mas aqui, ó. Eu tenho um script de instalação. Você executa no seu ambiente e vai funcionar de boa. Se você tem a instalação feita com o Docker Desktop, ele já vem instalado por padrão.

**[05:57]** Você já pode sair utilizando. Inclusive, ele tem uma integração irada com o Docker Desktop. Então, vai ser muito mais fácil você estar utilizando ele, certo? Então, feita aqui a instalação, eu, no caso aqui, já tenho, se eu vir aqui, Docker Scout, ele já tem aqui instalado. Mas, agora, a gente pode seguir em frente e fazer aí, na prática, a verificação de segurança da imagem.

---

← [Introdução](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a01-introducao.md) · [Docker Scout - Verificação Simples de Imagem](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a03-docker-scout-verificacao-simples-de-imagem.md) →
