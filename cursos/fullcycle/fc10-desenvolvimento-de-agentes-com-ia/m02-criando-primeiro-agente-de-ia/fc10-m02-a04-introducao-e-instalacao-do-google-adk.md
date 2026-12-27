---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Criando primeiro agente de IA"
aula: 4
titulo: "Introdução e Instalação do Google Adk"
duracao: "05:40"
status: transcrita
conteudo_id: 18095
video_id: "634560bc-9ff0-4bb7-aaf0-fd8e83d1160e"
temas: []
---

# Introdução e Instalação do Google Adk

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Criando primeiro agente de IA](fc10-m02-criando-primeiro-agente-de-ia.md)

← [Configuração da Conta no Google API Studio](../m02-criando-primeiro-agente-de-ia/fc10-m02-a03-configuracao-da-conta-no-google-api-studio.md) · [Criando Primeiro Agente](../m02-criando-primeiro-agente-de-ia/fc10-m02-a05-criando-primeiro-agente.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos fazer a introdução ao Google ADK, ou somente ADK, que significa Agent Development Kit, ou Kit de Desenvolvimento de Agentes, que é o framework mais popular do momento para que nós possamos criar os nossos agentes de IA. Esse framework foi lançado em 2025. E é interessante porque ele não foi criado para que fosse disponibilizado exatamente para o mundo inteiro. Ele rodou um ano antes na infraestrutura internamente da Google até que ele fosse disponibilizado. Então, tudo que nós usamos para criar os nossos projetos, a Google está utilizando da mesma forma para criar os seus agentes internos.

**[00:52]** Então isso passa uma grande confiabilidade. Este site que está em aberto é a documentação oficial da web. Nós temos tudo que é necessário para ter as noções básicas. Logo aqui de cara nós já vemos que existe suporte para várias linguagens de programação, como Python, JavaScript, TypeScript, Go, Java e Kotlin. Mas a questão é que para Python não tem comparação. Sempre esse repositório aqui, que é a base para o Python, é o que vai estar mais atualizado, que vai ter mais participações, pelo menos no momento. Inclusive, a versão que nós vamos utilizar no curso, que é a versão 2, ela não está nem documentada para outras stacks ainda.

**[01:46]** Isso está sendo criado. Agora, para Python, sim. Então, é exatamente por isso que nós estamos escolhendo Python. Então... Esse ponto da versão é relevante porque temos o ADK Python versão 1.0, ele vai funcionar durante um bom tempo, mas o nosso foco é nesta versão 2. E aí nós já pensamos em situações que seriam desafios para que a gente pudesse desenvolver os nossos agentes utilizando IA. É porque se você pega qualquer modelo de inteligência artificial... ele não vai ter nenhum treinamento para a versão 2.0 do ADK. Eu vou até mostrar isso depois, mas o que eu tenho feito é pegar esse repositório aqui e acrescentar ele na parte de docs, de forma separada, para que a IA pudesse ler.

**[02:43]** E tem também a parte de documentação que está presente aqui. É só colocar ADK, vamos ter o ADK Docs. O que está aqui é a mesma coisa que está aqui no site, mas aqui obviamente está para a web. Mas no momento nós não temos que nos preocupar, que nós não vamos desenvolver utilizando um agente de IA qualquer, nós vamos desenvolver tudo do zero, mas já são dicas que são muito relevantes. No ADK Python temos a versão 2.2.0 como a última versão. Então fique ligado no momento que você for fazer alguma instalação, porque provavelmente não vai ter ainda uma versão 3 tão cedo.

**[03:35]** Mas uma versão 2.5, 2.6 pode ter algumas breakchains. Nós vamos usar o que há de mais fundamental do ADK, mas esses detalhes precisam ser observados. Vamos para a IDE. Então com o UV eu vou fazer um add google-adk com 3 iguais, isso aqui é uma anotação para especificar a versão, com 2.2.0. Então veja como que é rápido. Então agora nós teremos aqui no PyProject a dependência adicionada, assim como se fosse em qualquer outro gerenciador de pacotes.

**[04:21]** E ela estará dentro aqui da pasta libs. Poderíamos ver aqui o Google ADK com todo o código fonte. Já conseguiu acessar tudo, inclusive até a IA consegue acessar também, o que é muito bom. Dentro da pasta binária, toda vez que tiver alguma biblioteca que tenha algum executável a ser adicionado, também vai vir para cá. Então já temos o executável do ADK e nós vamos utilizá-lo bastante durante as aulas. Então está tudo certo. Podemos até fazer, uma vez que nós estamos com o Virtual Env ativo, como esse que está aqui, se não estivesse não daria para poder fazer, posso editar apenas ADK, vou usar aqui "-help", então ele está funcionando corretamente.

**[05:17]** Temos várias opções para poder lidar de forma geral com os agentes, nós conseguimos fazer a execução deles, rodar testes. Rodar debugs, enfim. Nós vamos construindo, usando isso ao longo do curso. Então, está tudo certo. Vamos partir para a criação do nosso agente.

---

← [Configuração da Conta no Google API Studio](../m02-criando-primeiro-agente-de-ia/fc10-m02-a03-configuracao-da-conta-no-google-api-studio.md) · [Criando Primeiro Agente](../m02-criando-primeiro-agente-de-ia/fc10-m02-a05-criando-primeiro-agente.md) →
