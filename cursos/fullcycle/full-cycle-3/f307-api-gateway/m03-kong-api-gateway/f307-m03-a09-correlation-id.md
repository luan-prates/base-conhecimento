---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "API Gateway"
modulo: "Kong API Gateway"
aula: 9
titulo: "Correlation id"
duracao: "08:10"
status: transcrita
conteudo_id: 8394
video_id: "e0045e40-79a3-413f-8183-3c09f6aeff2a"
temas: []
---

# Correlation id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [API Gateway](../f307-api-gateway.md) › [Kong API Gateway](f307-m03-kong-api-gateway.md)

← [Plugins](../m03-kong-api-gateway/f307-m03-a08-plugins.md) · [Rate limiting ip](../m03-kong-api-gateway/f307-m03-a10-rate-limiting-ip.md) →

## Transcrição

**[00:00]** Bom pessoal, na aula anterior a gente viu o que são plugins, o que eles fazem, como que eles atuam, então nessa aula a gente vai ver um pouquinho sobre como configurar um plugin. O plugin que a gente vai começar é o mais simples, dentro de uma inscrição HTTP, a gente vai entender um pouco ele, porque ele pode ser um bom início para a gente. Então a primeira coisa que a gente vai fazer é ir lá no Cong Hub e encontrar o plugin. No meu caso aqui, eu escolhi o plugin Correlation ID, porque ele é o mais simples e é muito útil esse plugin, a gente vai entender porquê. Então, em geral, essa é a cara de uma página de plugin dentro do Cong Hub, ele tem um título, ele tem alguma seção de configuração de referência, ele também tem aqui do lado direito, se vocês olharem, ele tem aqui na tela, ele tem algumas informações importantes.

**[01:07]** Então tem uma espécie de hint da parte, como fazer a configuração e tal, mas tem uma parte importante que para a gente faz sentido aqui. Primeiro, a versão do plugin, então 2.0.x, quem que fez o plugin, porque lembra que eu falei sobre o plugin de comunidade, você pode, alguém pode ter feito a quantificação do plugin, nesse caso aqui foi a Cong, qual é a categoria do plugin, ele será compatível com o modelo DBLS, que a gente viu no modelo deployment lá, que é aquele que você faz via arquivo de configuração, então está aqui, aqui é o modelo de licença, no caso que ele é open source, você pode pesquisar, quais os protocolos que ele consegue atuar e a versão do Cong, então aqui, a gente está usando a 2.0.1, então é compatível, então esse lado direito aqui é bem importante para você ver algumas informações sobre o plugin, lembrando que nesse caso específico a gente está falando do Correlation ID, que o Correlation ID faz, na verdade ele faz o seguinte, ele coloca no request, no response, um identificador único, então isso era muito comum nas arquiteturas voltadas à SOA, que você tivesse uma espécie de identificador único, que passasse pelos serviços, muito parecido com a ideia de OpenTracing, que você passa alguns headers, nesse caso é um único header identificado que o Cong vai gerar para a gente, e vai colocar no request e no response

**[02:47]** se eu quiser, então aqui, a parte de configuração, referência de configuração, é bem legal porque existem algumas maneiras de você configurar o Cong, então aqui embaixo tem como você faria a configuração chamada de API, para a Kubernetes que a gente vai ver no próximo módulo, usando o DBLs, usando as ferramentas do Cong, então é bem importante que você leia isso para entender a configuração, e lembra sobre precedência e tudo mais, e sobre onde a gente pode colocar o plugin, ele permite que a gente coloque o plugin na rota, no consumer e globalmente. Então, a gente vai começar usando o RelationID, então é essas as informações que a gente vai, que a gente precisa para olhar a configuração do plugin, embaixo aqui tem a identificação de cada parâmetro que você pode colocar no plugin, usando a rota, o consumer e tudo mais, ecodownstream e tudo mais, então, isso é importante para a gente, aqui, speculation, tudo mais. Então, vamos lá e vamos configurar o plugin, então eu estou aqui no Cong, lembra que a gente subiu, lembra do nosso Docker Compose aqui, com todas as techs necessárias para sobre o Cong e tudo mais, vamos lá então, configurar o plugin. Nesse caso, eu gostaria que todos os meus requests que passassem pelo Cong tivessem com o RelationID, e eu vou fazer isso, então eu vou usar, se eu quero que todos utilizem o RelationID, nada é mais justo do que eu colocar em global, então eu vou vir aqui

**[04:31]** e colocar plugins, cliquei em plugins e vou colocar em global plugins. É importante saber que na hora que eu faço um request para a minha aplicação, ela devolve alguns headers do Cong, mas esses headers são relacionados ao tempo de processamento do Cong, quanto tempo o Cong demorou, ou o RoboStream demorou para responder e qual foi o tempo de processamento do Cong, lembra tudo isso em milissegundos. Então, temos os headers aqui, mas não tem nada sobre o RelationID, vi e vi, mas não tem nada sobre o RelationID, vamos ver se isso funciona. Então, não tem nada, vamos lá, vamos colocar o plugins. O plugin de RelationID, lembra que ele está na fase de Transformation, na categoria de Transformation, então vamos lá, clicar aqui em Transformation, e tem aqui o RelationID. Aqui em Consumer, se eu quisesse colocar para um consumidor específico, eu não quero, eu quero colocar para todos. Aqui o nome do header que ele vai botar, eu não quero que chame Cong InquestID, eu quero que chame InquestID somente, eu quero que seja um ID, eu não quero mais um contador não, eu quero que seja somente um ID, e eu quero que esse RelationID seja enviado para quem está chamando, eu preciso dessa informação, porque ele pode utilizar em algum trabalho filosofal dele. Então, eu vou lá, aqui coloco, configurar, e o plugin foi configurado com sucesso, a gente pode ver aqui o RelationID aqui nessa lista, e vamos ver se aconteceu

**[06:14]** alguma coisa aqui na nossa requisição. Vamos lá, opa, opa, parece que chegou um novo header aqui, InquestID, que foi o que a gente enviou, e o ID. Olha que legal, então, isso é bem importante, porque você pode repassar esse, lembra, esse InquestID ele é gerado nas fases iniciais do Cong, então você pode repassar isso para o seu upstream, para o seu serviço, para ele logar essa informação também, e você tem uma espécie de OpenTrace, só que usando somente o header InquestID. Veja como é importante, e é bastante simples, você fazer a configuração de um plugin de RelationID no Cong, você só informa qual a maneira que você quer, se você quer globalmente ou não, e o jeito de gerar o ID, e isso funciona.

**[07:11]** Então, nesse vídeo a gente configurou um plugin, a gente configurou o plugin RelationID, e a gente já viu na prática como ele atua, e a gente está vendo aqui, fazendo as requisições, você perceba que o InquestID vai mudando, e esse InquestID, lembrando, é importante que você repasse para todos os serviços envolvidos naquela transação, para que você tenha um controle de log, para que você consiga ver esse InquestID dentro do seu log, para que chegue na sua aplicação, para você fazer alguma espécie de manipulação, então é isso. Então pessoal, a gente fez a configuração do plugin RelationID, no próximo vídeo a gente vai colocar um plugin um pouquinho de segurança, a gente vai colocar um rate limit global, então para a gente ver como funciona o configurator, aplicando o rate limit global, então até lá pessoal, até mais.

---

← [Plugins](../m03-kong-api-gateway/f307-m03-a08-plugins.md) · [Rate limiting ip](../m03-kong-api-gateway/f307-m03-a10-rate-limiting-ip.md) →
