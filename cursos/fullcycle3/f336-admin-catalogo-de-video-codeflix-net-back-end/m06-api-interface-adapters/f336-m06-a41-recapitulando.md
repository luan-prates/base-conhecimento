---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "API - Interface Adapters"
aula: 41
titulo: "Recapitulando"
duracao: "06:26"
status: transcrita
conteudo_id: 8217
video_id: "8d9adcdd-491a-4b52-a3be-e3c6963d84cc"
temas: []
---

# Recapitulando

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [API - Interface Adapters](f336-m06-api-interface-adapters.md)

← [Alterando os demais testes para lidar com meta e data na listagem](../m06-api-interface-adapters/f336-m06-a40-alterando-os-demais-testes-para-lidar-com-meta-e.md) · [Apresentação do capítulo](../m07-dominio-genre/f336-m07-a01-apresentacao-do-capitulo.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nesta aula aqui a gente vai recapitular o que a gente viu nesse capítulo, no capítulo 5, que foi o capítulo que a gente fez da API. Tem ideia ali na camada de interface adapters e a parte dos controles, a parte que a gente recebe as requisições. Então foi bem legal. E bom, vamos aí então rever um pouco do que a gente viu. Em primeiro lugar, teste end-to-end. A gente fez o setup, fez o teste end-to-end, ou seja, o teste de ponta-a-ponta. A gente chamou a API de maneira externa, a gente criou ali todo o aparato para, de maneira externa, bater, fazer um request nos endpoints da API e a gente viu todo o fluxo rolando até o banco de dados. Isso foi bem legal. Enfim, teste end-to-end é bem legal para dar uma segurança para a gente. A gente testa o unitário, testa a integração e testa a aplicação completa de ponta-a-ponta, que foi o que a gente fez agora. Isso é bem bacana mesmo.

**[00:52]** E também, um destaque, a gente seguiu com o TDD. A gente sempre fez, mesmo sendo o teste end-to-end, desenhou o teste end-to-end, colocou o que a gente esperava dos asserts, o que a gente esperava que acontecesse, foi lá e desenvolveu. Então, isso é bem legal. Também o Web Application Factory que a gente trouxe para eles que estavam utilizando para os nossos testes também é bem legal. Ficar ciente desse carinha aí e usar ele bastante. Porque é a maneira que a gente tem para fazer o teste end-to-end. Eu poderia fazer o teste end-to-end subindo em API de maneira padrão, dar o .NET Run ali ou subir um container e rodar o teste end-to-end por fora. Mas é muito legal rodar o teste end-to-end no mesmo processo ali com o Web Application Factory, que aí eu consigo até entrar, ver quais são os serviços, pegar as configurações ali conforme a gente fez também, caso necessário.

**[01:43]** Enfim, eu consigo fazer bastante coisa legal. Então, é legal a gente usar o In-Process ali e usar o Web Application Factory para subir a nossa aplicação para a gente fazer bastante coisa legal. Beleza. Outro ponto aí também foi o setup de maneira geral do projeto, a questão das injeções de dependência, bastante coisinhas que a gente fez ali. Entender bem o ASP.NET MVC Core foi o que a gente fez ali. A gente utilizou bastante coisinha legal do framework, isso é bem legal. E é bom que a gente vê aí também, porque é aqui que entra o ASP.NET MVC Core. E muitas vezes a nossa aplicação inteira a gente faz baseado no framework. Se a gente for ver, o framework entrou somente agora, no finalzinho, na ponta da nossa API. A application, domínio, infra, está tudo independente do framework do ASP.NET Core MVC.

**[02:28]** Poderia ser até um Windows Form ali, alguma outra coisa. Mas enfim, é bem legal a gente ver que o framework entrou somente nesse finalzinho. Isso é bem bacana. Beleza? Bom, outro ponto aí também, que é legal destacar, o nosso gestão unificada de exceptions ali, tratamento unificado de exceptions. O tratamento é melhor que a execução. O tratamento unificado das exceptions, através de um filtro global de exceptions. Então, isso é bem legal a gente fazer também, porque aí a gente solta exceptions em qualquer lugar e vai tratar ele em um ponto único ali. Isso é uma boa prática. É melhor que você ter vários tratamentos de exceptions em vários momentos do código. Claro, às vezes a gente precisa ter. Mas, de maneira geral, é legal a gente ter um filtro global, para não precisar ficar em todo o controller, colocando ali um cache, etc.

**[03:13]** Mas, claro, tem essas exceções. Beleza? E bom, outro ponto aí também. A gente fez o nosso banco containerizado, trabalhando com o banco e a aplicação containerizada, quando rodou, debugou, tudo containerizado com a ajuda do Docker Desktop. Poderia não usar o Docker Desktop? Poderia. Daria para usar direto o WSL ali. Porém, a gente viu que a integração com Visual Studio, com o Docker, através do Docker Desktop, é muito, muito massa. Essa integração tem um drawback aí, para companhias que faturam, se não me engano, mais de 20 milhões. Enfim, companhias maiores têm que pagar licença, companhias menores que usam o pessoal, usam para estudo, etc. É gratuito aí, então está tranquilo. Mas, companhias grandes têm que pagar licença.

**[03:58]** Então, tem um drawback aí. Daria para usar o WSL na empresa onde eu trabalho, no dia a dia, além de ser o produtor aqui na Full Cycle. Eu acabo tendo que utilizar o WSL diretamente. Mas, com certeza, o Docker Desktop facilita muito a vida. Beleza? E, bom, vamos aí para o próximo. O setup é a utilização das migrations. A gente também fez o setup das migrations. A gente fez um environment próprio para as migrations, que é bem legal também. Às vezes, a galera fica tendo que mudar os configurations para bater na migration, para bater aqui. Ou fazer algumas gambiarrinhas ali, fazer um container que roda a migration. Mas, não, dá para a gente fazer um environment próprio da migration e esse environment a gente trata de outra maneira. Diferente do environment do test-end-to-end, diferente do environment do momento. Então, dá para a gente usar os environments de maneira bem consciente ali, de maneira bem legal, para a gente conseguir separar esses ambientes e essas configurações.

**[04:45]** Que é o que a gente fez. E isso é bem massa e merece destaque aí também. Bom, também a questão que a gente fez ali as alterações dos contratos, aí eu acho que os dois aqui é referente ao contrato e à saída da API. Tanto aquela questão de colocar exemplos, como também a questão de colocar os objetos dentro do Mera, dentro do Ndeira. Isso aí foi bem legal da gente fazer, porque também a gente viu que, poxa, eu consegui alterar a saída, alterar exemplos para CamelCade, na entrada, alterar CamelCade para exemplos na saída, de maneira bem tranquila. Eu só mudei um pequeno ponto lá na frente, na API, que é a API, Interface Adapters, que é o cara responsável por cuidar dessa tradução. Ele vai receber um input e transformar da maneira mais legal para quem está internamente, para a nossa application, para o domain, etc.

**[05:35]** Ele vai da maneira mais conveniente, seria a palavra certa. O nosso Interface Adapters, ele pega algo do mundo externo que vai entrar na nossa aplicação e transforma da maneira mais conveniente para a aplicação, mais conveniente para a application. Que é, veio de fórums NFT, de JSON, eu transformei em um DTO bonitão, DTO de input do meu use case e passei para o application. E o inverso também. Eu pego os dados que a minha application retorna e transformo da maneira mais conveniente para quem está chamando. E a maneira mais conveniente era o use case e um objeto de saída, com data e meta, que foi o que a gente fez também. Isso ficou bem legal. Enfim, foi isso aí que a gente fez nesse capítulo. Espero que vocês tenham gostado. E a gente inicia aí, na próxima aula, o próximo capítulo, beleza? Obrigadão por estar comigo mais uma vez.

**[06:20]** Beleza? Obrigadão por estar comigo mais uma aula. Muito obrigado mesmo. E até a próxima, hein? Abração.

---

← [Alterando os demais testes para lidar com meta e data na listagem](../m06-api-interface-adapters/f336-m06-a40-alterando-os-demais-testes-para-lidar-com-meta-e.md) · [Apresentação do capítulo](../m07-dominio-genre/f336-m07-a01-apresentacao-do-capitulo.md) →
