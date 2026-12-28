---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Introdução"
aula: 3
titulo: "Arquitetura de Solução"
duracao: "05:32"
status: transcrita
conteudo_id: 18108
video_id: "81a5f6a8-3585-4637-b92e-478ffab1b5db"
temas: []
---

# Arquitetura de Solução

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Introdução](fc11-m01-introducao.md)

← [Arquitetura Corporativa e Tecnológica](../m01-introducao/fc11-m01-a02-arquitetura-corporativa-e-tecnologica.md) · [Arquitetura de Software e Consolidação](../m01-introducao/fc11-m01-a04-arquitetura-de-software-e-consolidacao.md) →

## Transcrição

**[00:03]** Bom, pessoal, no vídeo anterior a gente falou ali mais sobre arquitetura tecnológica e também arquitetura corporativa, né? A gente fez um resumo ali no meio de toda essa história. E agora a gente vai falar sobre arquitetura de solução. Essa aqui, ela é muito importante para esse nosso módulo. Por quê? Porque a arquitetura de solução, ela fica entre o negócio e a tecnologia. Ela pega uma necessidade de negócio e transforma isso numa solução viável. E repara que eu falei solução, não necessariamente um software novo que a gente vai desenvolver. Às vezes a melhor solução é criar um sistema novo, mas às vezes é integrar sistemas existentes, às vezes é comprar ali um SaaS, às vezes é automatizar um processo e às vezes é mudar algum fluxo operacional ou combinar várias coisas.

**[00:50]** Então a arquitetura de solução olha para o problema como um todo e ela considera sistemas existentes, integrações, dados, pessoas, processos, fornecedores, custos, risco, operação e impacto ali pro negócio, então imagina que uma empresa quer melhorar o atendimento ao cliente usando tecnologia. A arquitetura de solução não deveria começar perguntando qual framework utilizar. Ela deveria entender o problema, o atendimento tá caro, tá lento, tem muita pergunta repetida. O time de suporte não encontra informação? O cliente está esperando demais? A empresa precisa reduzir custo? Qual é a melhor experiência que eu posso dar? Você quer aumentar a escala? A gente quer atender mais canais? Então, dependendo da resposta, a solução pode ser completamente diferente. Pode ser um chatbot, pode ser uma base de conhecimento melhor, pode ser uma automação interna para um atendente ou pode ser uma integração com o CRM.

**[01:43]** Não interessa. O grande ponto pode ser até a utilização da IA. Mas a ideia pode ser, de forma geral, simplesmente melhorar um processo. Então você consegue perceber a diferença que a arquitetura de solução não é sair implementando. É desenhar uma solução que resolve um problema do negócio de forma viável. Então, normalmente, quando a gente está falando em arquitetura de solução, eu consigo trabalhar com um jogo de Legos, vamos dizer. Então, imagina que eu tenho uma determinada aplicação, que ela tem que falar com uma outra aplicação, e no meio de tudo isso eu posso perder dados. Então, eventualmente, eu posso colocar camadas intermediárias que garantam que esses dados não vão ser perdidos.

**[02:29]** Imagina que eu tenho um software A, um software B, eu posso jogar isso para um Apache Kafka, o Apache Kafka pode jogar isso para um outro sistema, pode ter um filtro de dados, pode trabalhar com outras... para daí o dado chegar já pronto ali para o software B. Ou diversos microserviços precisam se conversar naquele momento. Como que vai ser a orquestração desses caras? Quais são as tecnologias que eu vou utilizar? Qual vai ser, sei lá, o cloud provider que eu vou utilizar? Quais ferramentas que o cloud provider, soluções que ele pode trazer para eu conseguir montar isso de uma forma mais rápida? Por outro lado é... Será que essas ferramentas não vão trazer um lock-in muito forte onde eu vou ficar preso nesse cloud provider?

**[03:15]** Então, quando a gente está falando em arquitetura de solução, a gente está pensando muito em requisitos, inclusive, não funcionais do sistema. A gente está pensando em latência, a gente está pensando em carga de usuários, a gente está pensando em escala, e isso muda completamente a forma de como você desenvolve software. Uma coisa é desenvolver um software... para atender 100 pessoas, outra 1.000, outra 10.000, outra 1.000.000. Então perceba que a solução, a forma de como isso é feito... muda completamente a estrutura e a arquitetura do software, porque a arquitetura de solução não está preocupada apenas com o software em si, com o código em si. Ela está se preocupando com tudo que está em volta da solução, principalmente as integrações que esse software vai tendo ao longo do tempo para a gente ter um input de um lado e um output que o cliente está precisando do outro.

**[04:12]** No meio de toda essa história, a gente entra com... Daí a gente tem muito na parte de system design. Então, todas essas contas e esses níveis de complexidade entram no meio da parte de arquitetura de solução. E é por isso que é importante entender que quando a gente ouve alguém falar de arquitetura de solução ou a pessoa é um arquiteto de solução... quer dizer que ele consegue ter uma visão geral de como que as coisas se integram, como as coisas se falam, quanto que essas coisas vão custar ali para a empresa. E cada vez mais a gente vê arquitetos de solução focados, por exemplo, em cloud providers. Então eu sou um arquiteto de solução para AWS, um arquiteto de solução para Google. Por quê? Porque eu entendo muito bem quais são as ferramentas, quais são as tecnologias daquele cloud provider que podem me ajudar a montar, e a integrar o problema que eu tenho para eu resolver o meu...

**[05:11]** para eu trazer a solução para aquilo que o meu cliente ali precisa. Então, a arquitetura de solução tem uma visão mais de alto nível em relação a um problema que a gente vai resolver, que é um pouco diferente da parte de arquitetura de software que a gente vai falar em seguida. Então, vamos nessa.

---

← [Arquitetura Corporativa e Tecnológica](../m01-introducao/fc11-m01-a02-arquitetura-corporativa-e-tecnologica.md) · [Arquitetura de Software e Consolidação](../m01-introducao/fc11-m01-a04-arquitetura-de-software-e-consolidacao.md) →
