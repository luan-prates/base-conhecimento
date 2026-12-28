---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Infra"
aula: 14
titulo: "Teste de integração no caso de uso de listar categorias"
duracao: "08:27"
status: transcrita
conteudo_id: 11155
video_id: "ba6d170a-cc6a-48a3-8144-359b6f5b7a06"
temas: []
---

# Teste de integração no caso de uso de listar categorias

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Infra](f339-m09-infra.md)

← [Testar repositório de categoria findone](../m09-infra/f339-m09-a13-testar-repositorio-de-categoria-findone.md) · [Trabalhar com datasets](../m09-infra/f339-m09-a15-trabalhar-com-datasets.md) →

## Transcrição

**[00:00]** Agora, se a gente rodar aqui os nossos cobertores de testes, agora aqui é o nosso terminal, .vendor, pega o binário aqui do teste, e ver que é a nossa cobertora de testes, vai ver que tá ok, tá 100%, maravilha! E agora, o que a gente vai fazer? Justamente um teste de integração. Se eu fizer um teste de integração aqui com o nosso use case de categoria, o nosso use case, eu já vou conseguir, por exemplo, fazer a integração de tudo, ou seja, verificar como que tá o comportamento do repositório, do nosso domain, porque quem orquestra tudo isso é o use case, então ele é a camada que orquestra o nosso domínio, que lida com a nossa camada de infra, enfim, então agora a gente vai fazer um teste de integração desse cara que a gente pega toda a estrutura do nosso projeto, ou seja, todo o coração da aplicação.

**[00:56]** Então eu vou começar por este carinha daqui, que é o mais complexo, vamos fazer por ele e depois a gente faz o outro que é o mais fácil. Então teste de integração fica dentro de testes, feature, aqui dentro a gente vai criar a mesma estrutura, vamos criar aqui, feature, esse cara tá dentro de core, tá dentro de categoria, dentro de categoria a gente tem a nossa camada de application, dentro de application a gente tem o nosso use case, dentro de use case a gente tem o nosso findCategoriesUseCase e o sufixo teste, contra PHP, maravilha, passa a abertura do PHP, e aqui a gente começa a nossa brincadeira. Então vamos testar o nosso findCategoriesUseCase, nosso método, é só isso, ele só tem um método.

**[01:49]** E vamos lá, deixa eu dar um use nesse cara, então já vamos começar aqui com tudo, vamos dar um useCase, recebe new useCase, importei ele, aqui ele espera o repositório, ou seja, ele na realidade faz o bind, deixa eu ver se eu cheguei a fazer esse bind, se não fiz o bind eu vou fazer agora. O seguinte, eu posso falar aqui, quando, deixa eu ver aqui no nosso providers, apps-service-providers, estão dando esse projeto de trabalho que eu acabei esquecendo, não tem o bind aqui, o que a gente pode fazer? Não só pode, mas deve. Posso fazer assim, diz, singleton, posso trabalhar com singleton, passa nossa classe abstrata, que é o nosso useCase, cadê, cadê o nosso useCase, e quando eu injetar essa interface, na realidade, não estou trabalhando com essa interface, mas, deixa eu ver se eu importei esse cara aqui, eu quero injetar o nosso, até agora, repositório, pronto.

**[03:01]** Maravilha, nosso bind está feito, importou aqui certinho, tudo bonitinho, deixa eu remover esse useCase, pronto. O nosso useCase agora não tem conhecimento da camada de infra, mas a gente fez o bind através da nossa aplicação, de forma que ele faz essa injeção automática. Voltando aqui para o teste, embora isso aqui não muda nada para a questão do teste, agora, como é um teste de integração, eu não precisaria necessariamente mocar, ou seja, eu não preciso mocar o nosso repositório, eu posso pegar a nossa classe concreta aqui mesmo, eu faço assim, repositório, recebe new, até agora, repositório, isso aqui já atenderia, e aqui no client, aí sim eu teria um ponto para trabalhar, que é o que a gente vai trabalhar aqui, que é o que eu passo no nosso repositório, e nesse client aqui, se a gente estivesse, por exemplo, trabalhando com um banco de dados, normalmente a gente joga dados para um banco de dados SQLite, é mais rápido para a gente fazer os testes, povoar esses dados e conseguiria simular os nossos cenários.

**[04:09]** No caso, agora, com o Elasticsearch, muda um pouco, eu até poderia subir um container, subir dados no Elasticsearch, pegar esses dados através de um arquivo, tem N estratégias, tem centenas de estratégias e todas estão válidas, pelo menos a maioria. Enfim, o que eu vou fazer para pegar dados que vieram do Elasticsearch? Eu vou criar um stub, porque aqui eu não preciso criar um mock, porque aqui é um teste de integração, então não faz sentido eu ficar mockando as coisas, então eu simplesmente crio um stub. O stub nada mais é do que um objeto que eu vou criar aqui, com valores fixos, então basicamente é isso. Então muita gente confunde, mas na prática é isso. Eu posso criar uma class fora aqui com o stub, depois eu vou fazer isso, mas por hora eu vou criar uma class de forma anônima aqui.

**[04:56]** E é bem fácil criar uma class de forma anônima no PHP. Então eu vou chamar essa variável aqui, de StubElastic, ou ClientElastic, ou Elastic, para criar uma class anônima. A gente faz new class, só isso. O new class é que eu defino os métodos. O que o nosso client tem? Basicamente ele implementa, ou seja, a gente sabe que é um client que implementa aquilo, e aqui ele espera um Elastic Client Interface. Ele tem que implementar essa interface. Nosso stub tem que implementar essa interface. Temos que implementar essa interface. Beleza? Então agora aqui, se eu passar esse stub para cá, aqui já não deu erro mais.

**[05:42]** Vamos ver, já não deu erro mais. Vamos ver aqui o que está dando erro. Ok, deixa eu fechar aqui e abrir de novo. Meu Elastic. Enfim, vamos continuar aqui. O que essa interface tem? Ou seja, as classes que implementam essa interface tem. Basicamente precisa implementar esse método. E aqui eu vou simplesmente retornar um array. Então por ora é isso. Nós temos o nosso stub. Elastic, já foi o nome.

**[06:29]** Implementou a interface. Beleza, a gente tem uma classe aqui que implementa a interface para atender o nosso categorio repositório. Vamos ver aqui dele. Client Interface. Está certo. Deixa eu ver se importei a escada. Importei, está certinho. Ainda não sei porque aqui está dando erro. Inesperada a variável repositório. Sem querer acabei pausando, não pausando, mas parando o vídeo aqui. E continuei fazendo o código como se estivesse gravando. Enfim, felizmente fiz pouca coisa até perceber a errata. Então, basicamente o que estava faltando era só um ponto e vírgula. Aí que eu terminei de implementar o nosso use case. Tudo certinho.

**[07:14]** E estou dando um dd no nosso response. Roda aqui o nosso teste. Já está ok. Então a gente já tem o pré encaminhado. Beleza. Então agora é começar a trabalhar com data sets. Ou seja, a gente passar dados aqui simulando vários tipos de retornos. Para ver como que comporta. Ou seja, para ver se o repositório está retornando os dados certinhos. Embora a gente tenha testes garantidos que o repositório retorne os dados certinhos. Mas a gente vai verificar a questão de quantidade, etc. Verificar se não tem nenhum erro nas nossas camadas. Na integração entre elas. Porque, por exemplo, a gente desenvolveu uma bicicleta. O pneu está funcionando. O guidom está funcionando. E o quadro da bicicleta está funcionando. De forma individual. Mas quando junta tudo, vai ver que aquele guidom não encaixa no quadro da bicicleta.

**[08:00]** A roda não encaixa naquele aro. Enfim. Então o teste de integração que a gente está fazendo a partir de agora. É verificar a comunicação entre todas as partes. Então agora para a gente testar isso daqui. É passar vários valores de forma dinâmica para a gente utilizar a data set. Para ficar mais fácil. Para não ter que ficar repetindo isso aqui várias vezes. E ver como que vai comportar em diferentes cenários. Então é isso aí. E bora para a nossa próxima aula.

---

← [Testar repositório de categoria findone](../m09-infra/f339-m09-a13-testar-repositorio-de-categoria-findone.md) · [Trabalhar com datasets](../m09-infra/f339-m09-a15-trabalhar-com-datasets.md) →
