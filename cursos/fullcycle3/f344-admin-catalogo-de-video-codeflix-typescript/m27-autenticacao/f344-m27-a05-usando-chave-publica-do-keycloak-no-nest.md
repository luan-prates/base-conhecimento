---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Autenticação"
aula: 5
titulo: "Usando chave pública do Keycloak no Nest"
duracao: "10:10"
status: transcrita
conteudo_id: 12209
video_id: "2a55f1cb-f2d9-402a-886d-f91e8429c0ae"
temas: []
---

# Usando chave pública do Keycloak no Nest

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Autenticação](f344-m27-autenticacao.md)

← [Primeiro exemplo de autenticação JWT no Nest](../m27-autenticacao/f344-m27-a04-primeiro-exemplo-de-autenticacao-jwt-no-nest.md) · [Gerando um certificado RSA próprio](../m27-autenticacao/f344-m27-a06-gerando-um-certificado-rsa-proprio.md) →

## Transcrição

**[00:00]** Salve, Nerds! Beleza? Continuando a nossa saga aqui no nosso CodeFlix, assistindo o catálogo. Nesta aula, nós vamos fazer ali o posicionamento da public key. Eu vou deixar algumas coisas claras de como que a gente não precisa do Key Cloak nem para poder ficar gerando ali os tokens, tá? A ideia é justamente que a gente pegue ali o certificado público do Key Cloak, como eu mencionei, e jogue-o no Nest para ele conseguir verificar se o token foi, de fato, gerado lá pelo Key Cloak. A gente não precisa de bater sempre no Key Cloak, isso seria totalmente ineficiente. Então, nós vamos pegar aquele certificado público, jogar numa variável, e aquela biblioteca do JWT já vai conseguir validar os tokens, tá?

**[00:50]** Então, bora aqui para o browser. Como eu expliquei que nós temos aqui acesso aos dois certificados, e o certificado privado, que é esse aqui, é um certificado que está codificado, protegido, apesar da gente ter esse acesso aqui, ele tem uma encriptação, você precisaria de uma senha para poder lidar com esse cara. Então, esse cara aqui a gente não tem que importar com ele. A gente tem que se preocupar apenas com a chave pública, que é esse menorzinho aqui, tá? A gente consegue pegar esse certificado público também pelo servidor do Key Cloak. Quando eu tenho um Open End Connect, ele expõe ali um endereço que nós vamos ter as...

**[01:39]** Isso aqui é público, tá? Servidor de Open End Connect, você vai chegar nele, ele vai ter essas informações aqui, qualquer um pode acessar. Informações de como o servidor se comporta, e aqui em cima, os links. Como que... Qual é o... Vamos colocar o Wisher. Quem vai ser o cara que vai assinar, que vai ser o gerador desse token, que é o nosso realme, nesse caso, olha aqui o endereço que a gente tem. Você passa barra realms, mais o realme, wellnone, Open End Configuration. Então, nós temos várias informações aqui, mas uma informação importante é que a parte de certificados, ó.

**[02:34]** Inclusive, ele abriu aqui no outro lado, inclusive, ele abriu aqui no outro browser que eu tenho, mas eu já tenho essa chamada aqui. Então, nós vamos ver os certificados. E aqui está o nosso certificado RSA. Esse aqui é a chave pública. Até por isso que outras ferramentas, como API Gateway, conseguem fazer a autoindicação automaticamente. Vamos ver se você passa ali a configuração do servidor via o endpoint.

**[03:19]** Ele tem acesso a isso, se atualizar e tudo mais, ele consegue pegar essas novas configurações. Inclusive, a gente até poderia fazer alguma coisa no Nest, para poder pegar esse certificado de forma automática, mas aí já entraria no outro nível, que seria a apiração, não tem necessidade nenhuma. Então, pessoal, uma vez que a gente tem acesso a isso, deve ter copiado ali. A gente vai colocar aqui na variável de ambiente. Então, vou ter um JWT Public Key. Nós temos que ter um cabeçalho, e como é uma variável de ambiente, ele tem que ficar em line.

**[04:05]** Então, nós vamos ter um barra N aqui depois desse cabeçalho, que o certificado mesmo vai começar aqui, e lá no finalzinho. Vou até copiar para ver se está tudo certo aqui. Está tudo certinho. E aqui no final, um outro barra N, e um barra N também no final. Então, esse header aqui, como se fosse uma tag, está abrindo e fechando o certificado, é indispensável que, senão, a Lib, que está ali por trás do Node, que é o JSON Web Tokens, que o Nesh acabou utilizando, não vai conseguir ler. E no caso de um JWT Public Key, é Private Key. Isso aqui vai ser interessante pelo seguinte. Nós vamos querer gerar tokens aqui, porque tem a questão de testes, ou por outros motivos.

**[04:59]** Então, é necessário colocar o certificado privado. Aquele certificado lá do QQL que não vai funcionar aqui. A gente teria fazer algumas configurações para poder lidar com ele. Então, a gente vai falar disso daqui a pouco, como que nós vamos lidar com isso. Nós vamos gerar um certificado nosso, que já vai ser suficiente para poder trabalhar. Mas essa variável aqui, o propósito dela, ela vai ser apenas para nos dar suporte aqui ao desenvolvimento. Ela não vai ter efeito nenhum em produção. Eu só preciso da chave pública. Aí no módulo do Nest, quando a gente vai iniciar o JWT Module, aí o início é um pouquinho diferente.

**[05:48]** Nós passamos a Private Key, que não é obrigatório. A gente está passando aqui apenas para efeitos de desenvolvimento. E a Public Key. Então, elas vêm lá do Config Service. Inclusive, a gente pode até fazer uma coisa aqui. Vamos colocar const Deixa eu pegar aqui. Deixa eu pegar essa partezinha aqui. Aí eu tenho um JWT Schema com as duas variáveis.

**[06:43]** As duas variáveis vão ser String. Aí ele vai criar aqui para mim. A questão é que a Private Key, ela é opcional. Então, a gente vai passar esse opcional aqui. Se eu não passá-la, ela não tem problema nenhum em produção. É claro que para desenvolvimento, se a gente for fazer alguma coisa de gerar um token, aí ela teria que ser passada. Então, mais uma configuração que nós vamos ter aqui. Ao fazer essa configuração, eu preciso falar também qual é o tipo de algoritmo que nós vamos trabalhar, que é o RS-256. Vai envolver o SHA-256.

**[07:29]** E aí ele vai saber, de fato, fazer a verificação do token dado o certificado público. A verificação do token não envolve o certificado privado. Inclusive, essa configuração aqui de global, no princípio eu nem tenho ela. Vou deixar ela comentada. Então, lá no off-guard, eu não preciso passar também o secret, porque quando eu não passo, ele vai pegar o próprio certificado. Eu não vou ficar puxando ele aqui novamente. Não tem necessidade nenhuma. Então, vamos fazer uma brincadeira aqui de verificar se a gente consegue acessar a nossa API com um token gerado pelo próprio Kikloke.

**[08:19]** Então, eu estou rodando aqui a minha aplicação. Nós temos aquele endpoint ao filar protegido. Se eu tentar acessar esse endpoint aqui com qualquer coisa, ele vai dar lá um 401. Beleza. Então, vamos criar um token com o Kikloke. Token de acesso. Um detalhe importante sobre a questão da inspiração do token. A gente vai olhar aqui que o token tem duração de 5 minutos, se eu não estou enganado. É 5 minutos mesmo. Então, a gente pode mudar isso lá no painel, claro, principalmente para desenvolvimento, para poder brincar, inclusive até para gerar um token que tem uma vida infinita, tem esses tipos de configuração.

**[09:07]** Então, vamos pegar esse... Eu já peguei o token. Espera aí, deixa eu gerar ele de novo. E até aqui. Beleza. Já tem 5 minutos para poder usar esse cara. Então, a gente passa o token grandão aqui no authorization. E olha só. Consegui passar. E agora, se eu passar qualquer coisa errada aqui, ele vai dar o 401. Então, é muito simples. Eu não preciso nem do Kikloke. Aqui, para que a gente possa brincar de autenticação. Então, basicamente, a questão de verificação de autenticação está pronta.

**[09:55]** A gente vai ter a parte de autorização que nós vamos falar sobre isso. Deixou de bola, pessoal. Entendemos esse passo do Kikloke. Vamos evoluindo aqui para a gente poder finalizar o nosso exemplo. É isso aí. E até a próxima.

---

← [Primeiro exemplo de autenticação JWT no Nest](../m27-autenticacao/f344-m27-a04-primeiro-exemplo-de-autenticacao-jwt-no-nest.md) · [Gerando um certificado RSA próprio](../m27-autenticacao/f344-m27-a06-gerando-um-certificado-rsa-proprio.md) →
