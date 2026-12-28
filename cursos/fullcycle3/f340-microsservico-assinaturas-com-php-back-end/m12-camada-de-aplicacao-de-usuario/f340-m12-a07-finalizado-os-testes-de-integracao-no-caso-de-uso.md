---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Aplicação de Usuário"
aula: 7
titulo: "Finalizado os testes de integração no caso de uso de usuário"
duracao: "14:23"
status: transcrita
conteudo_id: 13480
video_id: "f877dfb1-8529-4d37-a4a3-4bb343e330eb"
temas: []
---

# Finalizado os testes de integração no caso de uso de usuário

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Aplicação de Usuário](f340-m12-camada-de-aplicacao-de-usuario.md)

← [Teste de integração no caso de uso de usuário](../m12-camada-de-aplicacao-de-usuario/f340-m12-a06-teste-de-integracao-no-caso-de-uso-de-usuario.md) · [Boas-vindas ao capítulo de eventos de domínio](../m13-eventos-de-dominio/f340-m13-a01-boas-vindas-ao-capitulo-de-eventos-de-dominio.md) →

## Transcrição

**[00:00]** Então agora nós vamos debugar este erro daqui, veja que não estou conseguindo pegar uma propriedade que eu tentei pegar do nosso endereço Então eu vou fazer assim, vou copiar esse cara aqui pra cima só pra gente debugar Vou jogar aqui em cima mesmo, pedir adress, recebe o adress E agora eu faço um dd aqui mesmo e faço um adress Eu vou tentar pegar por exemplo, cidade Vamos ver o que acontece nessa brincadeira aqui Apenas esse teste, podia colocar um only ali também, olha tá pegando certinho Se eu tentar pegar state, no momento eu tentei pegar uma propriedade que não existe Não sei lá no use case, no próprio output Country Context ok Zip Code As vezes você pode ter tentado pegar o Zip Code Zip underscore code Switch Elisa Number, veja que eu não informei o number O erro pode estar por aqui Olha, deu um erro Peguei esse endereço, vou dar uma implementação Pode ser novo, ah tá Vou fazer assim, deixar um número com valor de full E vazio

**[01:44]** Vamos ver aqui Beleza, já não deu aquele erro mais Porque aqui eu sempre espero que retorne um string Se eu usasse um cache aqui, talvez resolveria também Vou rodar aqui o teste novo Vamos ver o nosso AMP Agora é importante rodar todos os testes, já que eu fiz uma mudança no nosso objeto de valor Esse aqui Switch, está tentando inserir no Veja que eu inseri o usuário, mas no momento de inserir o endereço está dando um erro Porque o Switch Ele não passou nenhum valor Beleza, vamos ver Pode ter sido lá no nosso Model, eu não coloquei o Switch Switch está aqui Aqui no nosso User e Poster E Veja que eu não estou passando o Switch Aqui Viu?

**[02:59]** Agora está dando um outro tipo de erro Veja Não encontrou Nenhum resultado Para o ModelUser ModelNotFallException Entender aqui o porquê Vamos ver se aqui já criou Vou remover as versões aqui para ver Anelas Mesmo erro Aqui ModelNotFallException É aqui que está retornado Tem um usuário sim Que está assistindo o Bonitinho Beleza Vou perder isso aqui tudo Também inseriu com sucesso Então aqui está ok Vamos ver se ele dá Vamos dar um refresh CD

**[04:41]** Vou deburrar o nosso User Usar novamente Opa Ele está aqui Provavelmente no momento que eu fiz o refresh Opa Ele está aqui Provavelmente no momento que eu fiz o refresh Vamos ver aqui o refresh Deu certo O erro foi no refresh Refresh ali que elisou tudo Vou tirar o refresh Deixar ele, para ver o que acontece Agora está dando outro erro O nosso id O valor Não tem um valor Provavelmente aqui Nesse convertModelToEntity O repositório Aqui O documento provavelmente está errado Vamos ver aqui O que tem no documento Vamos ver O documento está certo Vamos ver aqui O valor que estamos passando Está inválido O valor aqui Está certo Se não me engano O valor aqui está certo

**[06:25]** 537 Vamos só vir aqui Para ver se o erro está aqui no repositório Para ver se o erro está aqui Vou verificar também Esse ModelType Cpf Cpf é outro ModelType Cpf está certo No final das contas ele está tentando criar isso aqui É provavelmente onde está o erro Está criando Está certo No final das contas Vamos ver aqui Eu acho que aqui está certo O problema já sabemos que não é o repositório Está inserindo tanto o usuário quanto o endereço Certinho Vamos ver aqui O erro é aqui sim Na realidade Vamos ver É o UID mesmo É o UID Eu estou indo lá no endereço UID ModelID Faltou um casting Do nosso UID O UID aqui no final das contas Se a gente debugar Vai ver que está retornando um valor de 1 Então o que a gente precisa fazer Eu vou mostrar aqui Aqui no nosso ModelUser Todos os models na realidade Porque aqui se eu tivesse

**[08:05]** Utilizando o HasUID Essa trait Vou tentar conseguir abrir Ela faz um casting Do nosso UID Eu vou fazer um casting do nosso UID Para o string Agora eu volto aqui só para debugar O que a gente tem Para verificar se ainda está retornando o valor de 1 Não pode Retornar o nosso String do UID Então Ainda está retornando 1 Está errado Aqui não tem um casting Tipo UID Vou dar um outro erro Tem um erro falando que esse casting Não existe, realmente não existe Isso aqui são implementações Que eu já fiz em outros lugares Eu vou fazer aqui Vou deixar esse trait Para ver Se ela quer abrir outra coisa Agora sim Só de utilizar essa trait já deu certo Todo lugar que eu tiver ID Eu utilizo dessa forma Veja como é que a gente fez aqui No plano A gente utilizou a trait E ela por si só já cuida de toda essa parte Para a gente fazer todos os castings necessários Então Mais fácil, vou remover isso aqui Vamos rodar de novo E vamos ver

**[09:47]** Agora outro erro Vamos ver Qual que é o nosso OutputUserDecl Não foi encontrado Vamos ver aqui Vai ter esse cara Vamos ver o que esse cara aqui é Um dd aqui OutputUserDecl NotFound Provavelmente agora lá é o nosso próprio use case Porque nem está chegando aqui No momento do nosso use case Ou seja OutputUserDecl Encontrando esse cara Aqui Entity Bonitinha nossa entidade Está perfeita O endereço, tudo exatamente como é Então OutputUserDecl Certo Está certinho O namespace Vamos ver se o nome do arquivo também está certo

**[11:27]** Output aqui, o nome do arquivo está errado É difícil pegar e dividir Sobrou aqui um i O código todo está certo Aí um nome de um arquivo que está errado Um detalhe tão pequeno De novo Vou dar um erro aqui Na nossa lastname Vamos ver Lastname Ver de novo Agora é o momento de pegar o valor do nosso cpf Tipo É esse tipo aqui Aqui que eu tenho que retornar o tipo Na verdade Que pode quebrar outras coisas agora E documento Certo Retorno o tipo e o documento Aí no caso eu pego o tipo Posso ter um string Vou relatar onde o string

**[13:13]** Vou pegar aqui no cpf Eu fiz aqui onde o string String Aqui no tipo Eu posso verificar o tipo Se é um instance of Cpf retorna cpf Caso contrário retorna um Vamos ver o que acontece Agora sim tem um outro debug Esse debug daqui Já resolveu mais bugs Acho que é um caso complexo de certa forma Aí passou Cpf test para rodar todos Como a gente mudou o objeto de valor é importante testar de novo E pronto Com muito custo a gente penalizou Até a próxima

---

← [Teste de integração no caso de uso de usuário](../m12-camada-de-aplicacao-de-usuario/f340-m12-a06-teste-de-integracao-no-caso-de-uso-de-usuario.md) · [Boas-vindas ao capítulo de eventos de domínio](../m13-eventos-de-dominio/f340-m13-a01-boas-vindas-ao-capitulo-de-eventos-de-dominio.md) →
