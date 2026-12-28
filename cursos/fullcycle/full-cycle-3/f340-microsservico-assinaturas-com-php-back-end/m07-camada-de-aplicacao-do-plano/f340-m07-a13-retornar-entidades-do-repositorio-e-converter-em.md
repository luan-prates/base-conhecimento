---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Aplicação do Plano"
aula: 13
titulo: "Retornar entidades do repositório e converter em um dto"
duracao: "08:35"
status: transcrita
conteudo_id: 12797
video_id: "1ea2de4f-25da-43e6-b5c0-f4c4ba1eb9d8"
temas: []
---

# Retornar entidades do repositório e converter em um dto

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Aplicação do Plano](f340-m07-camada-de-aplicacao-do-plano.md)

← [Fazendo mais validações dos valores retornados pelo dto](../m07-camada-de-aplicacao-do-plano/f340-m07-a12-fazendo-mais-validacoes-dos-valores-retornados.md) · [Criando o caso de uso de inserir novo plano](../m07-camada-de-aplicacao-do-plano/f340-m07-a14-criando-o-caso-de-uso-de-inserir-novo-plano.md) →

## Transcrição

**[00:00]** Continuando aqui nossa saga, o que a gente vai fazer agora? Eu vou fazer na realidade uma modificação e essa modificação é bem importante do ponto de vista de dados que a gente trabalha no nosso projeto. Por exemplo, vamos olhar aqui, a gente tem uma interface que é justamente, dentro do nosso domínio, a gente tem aqui a interface do repositório, que é essa daqui. Beleza! O grande ponto é que a gente vai retornar um STD Class. Não tem nenhum problema quanto a isso, mas, para o que a gente vai precisar fazer, isso aqui vai pegar um pouco, não que esteja errado. Mas, concorda comigo que seria melhor a gente retornar um próprio plan? Ou seja, uma própria entidade? Sim, seria melhor.

**[00:45]** Então, o que muda neste ponto? Agora ainda está fácil de fazer qualquer alteração, de a gente reanalisar as estratégias e por aí vai. Então, o que a gente tem que fazer aqui? Eu posso documentar e retornar um array de plano. Por ora, apenas isso. Se eu rodar o nosso teste aqui, o que vai mudar? Provavelmente nada. Tudo continua funcionando normal. Beleza! Mas, a gente tem um stub. Vamos olhar aqui, a gente tem um stub. Este paginete é um stub. E aqui eu já tenho que mudar nele para ele implementar esta interface. Vamos falar que vai retornar um array de plano. Beleza! E é isso. Beleza!

**[01:30]** Então, só muda a documentação dele, para dizer exatamente o que vai retornar. Mas, qual é o grande ponto agora para a gente? É que aqui, neste carinha, eu vou começar primeiramente pelo teste, para evitar o teste falhar. Neste cara aqui. No nosso application, neste daqui, que retorna todos os planos. Então, simplesmente retorna nos itens. O que eu vou fazer? Eu poderia até retornar o... exatamente como tem que ser, ou seja, o array de plano. Aí agora a gente conseguiria validar isso. Conseguiria validar. Mas, eu posso converter este array de plano. A mesma estratégia que a gente fez aqui. Eu converto ele para... para o Entity, ou seja, para este Output.

**[02:15]** Então, vou retornar um Output. Este Output daqui. Ele vai retornar em itens. Este outro Output. Aquele Output que retorna um plano específico. Vai ficar mais conciso os dados. Então, vou fazer aqui o nosso teste, para justamente ele falhar. Então, vamos lá. Vamos pegar o nosso... GetPlan. UnityTest. Isto daqui. Beleza? Hoje, por enquanto, neste itens aqui, a gente simplesmente verifica se é um array. Mas, eu vou pegar item por item. Por enquanto, vou fazer ele bem feio, vou fazer um ForIt aqui mesmo. Depois a gente refatora isso. Então, eu faço um ForIt. Pego nossos itens.

**[03:00]** Já que é um array. Marquei de item. Certo? E eu vou verificar se cada item. Faço um Expect. Item. E aqui eu verifico que ele é. Então, ToBeInstance. InstanceOf. E eu verifico se é a instância presente. Se eu estivesse trabalhando com um plano. Podia verificar se é uma instância de plano. Para verificar se realmente está retornando um plano corretamente. É que agora, você trabalha como quiser. No caso. Eu vou verificar se eu estou retornando. Output. Se cada item é um OutputPlan de To. Não OutputPlan, mas um OutputPlan. Para garantir que eu estou convertendo esse valor. Se eu rodo isso aqui, já vai falhar. Tem que falhar mesmo.

**[03:45]** Assim eu espero. Opa. Ah, porque nossos itens não retornam nada. Então, eu simplesmente não consegui validar. Então, o que a gente faz? Cada nosso Stub. Aqui no Stub. Fabrica o nosso Stub. No construtor eu posso passar os itens. Então, vamos passar aqui alguns itens. Para o nosso construtor. Que é justamente o que ele vai retornar depois. Então, esses itens é um Array. E nesse Array eu posso passar. É que eu. Não chega atrapalhar o nosso. UnitTest. Então, eu passo aqui um Name. E apenas isso. Name, que é mais o que eu sou obrigado a formar.

**[04:35]** O nosso Plan. Name é Description. Então, vamos passar aqui uma Descrição também. Perfeito. Vou passar mais alguns planos. Plano 1. Plano 2. Plano 3. Plano 4. Agora sim vai falhar. Falhou. Muito bom. Agora deu um erro de validação. Na realidade. Coloquei a nossa Descrição. Que é a questão da validação. Porque a nossa entidade. Ela se valida. Vamos olhar aqui o nosso Validate. Ele tem as especificações. A Description precisa ter no mínimo 5 caracteres.

**[05:23]** Description. Ele falou o motivo errado. Eu podia molcar as nossas entidades? Poderia. Mas não chega a quebrar tanto. Ele já deu o erro que a gente precisa. Vamos ver o que a gente ainda pode fazer. Aqui então. Eu vou refatorar esse cara. Aqui ao invés de fazer um ForEach. Eu posso utilizar um ArrayMap. Tem outras formas também. No ArrayPanMap a gente passa uma função de callback. Eu poderia passar uma Function. Mas eu posso usar um ArrowFunction. Se a gente passar essa função de callback. O segundo parâmetro. É meio estranho. Vamos tentar. Passo aqui a nossa Array dos Itens.

**[06:09]** E aqui a gente faz a nossa Function. Vou chamar cada item aqui de Item. Que no caso vai ser o nosso Output. E aqui a gente faz esse Expect. Arrasa esse Expect pra cá. Fica mais enxuto. Ou nunca alguém a gente matou um ForEach. Aqui vai continuar falhando da mesma forma. Porém o nosso código ficou mais elegante. Vamos ver. Maravilha. O mesmo erro aqui. Porque não está retornando uma instância. Agora está retornando uma class. Se eu tivesse feito aqui. Verificasse se ela é uma instância de Client. Isso que vai passar. Vamos ver se passa. Perfeito. Veja que se eu quiser trabalhar retornando um plano. Não teria problema algum.

**[06:55]** Mas a gente ter o nosso Output ali. Com a definição certinha do que é para retornar. Faz meio sentido. O problema é que o teste falhou. Agora a gente vem aqui. E faz esse teste passar. Então para isso eu vou converter esses itens. Que é um Array de planos. Para um Output. O que eu faço com o ArrayMap. Para converter esses itens. Beleza. Aqui a gente pega o nosso ResponseItems. E aqui a gente faz a conversão. Para conversão a gente tem o nosso Output. Plan. Output. Plan. AtomMapFromEntity. Que converte a entidade.

**[07:41]** Para o tipo. Certo. Teste de Entity. Porque é o que a gente tem no final das contas. Beleza. E aqui eu chamo de Items. E a gente recebe o nosso ArrayMap. E beleza. Com isso a gente já fez. Essa conversão. Onde a gente converteu a rede de cada entidade. Para o tipo Output. Teoricamente é para passar. Passou. Com isso a gente conseguiu fazer uma mudança bem significativa. E funcionou. E como eu disse. Se eu tivesse retornado aqui um plano. Faria certo também. O importante foi que com o teste.

**[08:27]** Eu consigo validar que realmente. Está retornando os dados do jeito que realmente tem que retornar. Feito isso. Está tudo certo. E bora continuar.

---

← [Fazendo mais validações dos valores retornados pelo dto](../m07-camada-de-aplicacao-do-plano/f340-m07-a12-fazendo-mais-validacoes-dos-valores-retornados.md) · [Criando o caso de uso de inserir novo plano](../m07-camada-de-aplicacao-do-plano/f340-m07-a14-criando-o-caso-de-uso-de-inserir-novo-plano.md) →
