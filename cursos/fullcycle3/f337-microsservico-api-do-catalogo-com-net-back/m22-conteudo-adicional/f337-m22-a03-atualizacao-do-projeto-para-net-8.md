---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Conteúdo adicional"
aula: 3
titulo: "Atualização do projeto para .net 8"
duracao: "06:08"
status: transcrita
conteudo_id: 13236
video_id: "55bb516d-7a12-40b7-a112-ec3488d03195"
temas: []
---

# Atualização do projeto para .net 8

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Conteúdo adicional](f337-m22-conteudo-adicional.md)

← [Autorização](../m22-conteudo-adicional/f337-m22-a02-autorizacao.md) · [Criando a pipeline de CI](../m22-conteudo-adicional/f337-m22-a04-criando-a-pipeline-de-ci.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso. E na aula de hoje nós iremos atualizar a nossa aplicação para a versão mais nova do .NET, a versão LTS mais nova. Bom, quando nós começamos a criar a nossa aplicação, nós tínhamos em fase preview o .NET 8, e portanto nós criamos a aplicação em .NET 7. .NET 7 é uma versão STS, Standard Term Support, como nós podemos observar aqui na documentação da Microsoft. E todas as versões STS, elas são versões intermediárias e elas possuem um tempo de suporte reduzido. Então nós podemos observar, por exemplo, que o fim do suporte para a versão 7 é 14 de maio de 2024, enquanto para a versão 6, a versão anterior, que é uma versão LTS, ela termina o seu suporte em 12 de novembro, ou seja, depois do término do suporte da versão 7.

**[00:52]** Então nós vamos atualizar para a .NET, que é a última versão LTS. Nós temos aqui um suporte até 10 de novembro de 2026, então bastante tempo, mas foi muito bom nós termos criado a aplicação em .NET 7, porque a migração para a .NET 8 fica muito mais simples, como nós vamos observar. Eu vou voltar aqui para a aplicação, estou com a minha ideia aberta, e nós precisamos fazer o seguinte para nós atualizarmos a aplicação. Nós vamos navegar aqui até o nosso source, e primeiro nós vamos até o nosso Dockerfile, para que a gente não esqueça. Nós vamos atualizar aqui as versões das imagens que nós estamos utilizando, vamos colocar aqui o Asp.NET na versão 8.0 e o SDK também na versão 8.0, beleza?

**[01:38]** Além disso, nós precisamos navegar até o nosso CSProje, e nós precisamos alterar o Target Framework, então nós vamos colocar aqui 8.0, e todas as libs, todos os packages que começam aqui com o Microsoft, a maioria dos packages na verdade, que começam com o Microsoft, eles requerem atualização também. Então nós temos, por exemplo, o Microsoft Asp.NET Core Open API, onde nós estamos na versão 7, que é a versão do .NET que nós estamos utilizando hoje, mas nós queremos atualizar para 8.0. Então a forma mais simples que eu encontrei para atualizar aqui, é no próprio CSProje, abrindo o arquivo, nós podemos digitar aqui 8, e ele já vai listar para nós as versões disponíveis, e dessa forma nós podemos escolher a versão mais atual.

**[02:27]** Então aqui, para esse package, nós temos 8.0.4, e nós vamos escolher essa nova versão. E nós faremos isso para todos os packages, todos esses packages da Microsoft, que estão na versão 7, que precisam acompanhar a versão do .NET. Então não tem muito segredo, é nós navegarmos aqui por todos os arquivos CSProje, e ir atualizando o Target Framework para .NET ou para NET 8.0, e atualizar também os packages para 8.0 ou alguma coisa, beleza? Então não faz muito sentido eu passar aqui alterando um por um, é uma tarefa um pouco tediosa, não faz sentido vocês ficarem vendo eu fazer isso, mas é claro que eu vou subir a aplicação atualizada lá para o nosso repositório, e dessa forma você pode conferir as versões aí, quando você quiser. Além disso, é importante observar que alguns packages que são da Microsoft, não necessariamente seguem aqui a mesma versão do .NET SDK. Então são packages meio que independentes, é só precisar observar a compatibilidade.

**[03:34]** Além disso, é muito importante também que você observe as Breaking Changes. Então, dê uma navegada aí na documentação da Microsoft, procure por Breaking Changes e dê uma olhada em todas as alterações, tudo que deixa de ter compatibilidade. Nós temos aqui diferentes tipos de compatibilidade, como incompatibilidade do binário, incompatibilidade de código e mudança no comportamento. É importante observar todas essas alterações. Mas, para o nosso caso, nada aqui se aplica, nós não precisamos se preocupar com nada, podemos simplesmente atualizar os packages, não precisamos alterar nenhum trecho de código ou nada do tipo, a nossa aplicação vai continuar funcionando, você pode executar todos os testes e você vai constatar isso também.

**[04:23]** Último detalhe, que eu havia me esquecido de mencionar, é o seguinte, caso você tenha aí na sua aplicação, então deixa eu navegar aqui até o diretório da minha aplicação, FC3 Catalog, eu tenho aqui o arquivo global.json, porque eu tenho várias versões do SDK aqui da minha máquina, eu trabalho com projetos em versões diferentes da SDK, então eu preciso informar de alguma forma com qual versão estou trabalhando para cada projeto específico, e nós fazemos isso utilizando o arquivo global.json, então é preciso que esse arquivo também seja atualizado, eu abri ele aqui, deixa eu pegar ele aqui para você dar uma olhada, deixa eu aumentar, beleza, aqui nós informamos a versão do SDK com qual nós estamos trabalhando nesse projeto, aqui está 7.0.0, você pode alterar para 8.0.0, ou para a versão mais nova aqui, que eu acho que é 101, tá, se você alterar para 101 vai dar certo, para garantir o correto funcionamento, basta você dar um .NET traço-traço list SDK e você verá as versões que você tem instalado, no meu caso é 8.0.201, eu coloquei 101, mas na verdade é 201, então atualizando o global.json, atualizando os arquivos csproje e atualizando também o Dockerfile, nós estamos aí com a nossa aplicação pronta e atualizada na versão 8.0.0 do .NET, beleza, foi bem simples, é um trabalho um pouco tedioso, simplesmente a atualização dos packages, mas além disso nós não temos nenhum problema relacionado ao código, tá, portanto espero que você tenha gostado e

**[06:06]** vejo você na nossa próxima aula.

---

← [Autorização](../m22-conteudo-adicional/f337-m22-a02-autorizacao.md) · [Criando a pipeline de CI](../m22-conteudo-adicional/f337-m22-a04-criando-a-pipeline-de-ci.md) →
