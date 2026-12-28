---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "CDC event processor"
aula: 1
titulo: "Configurando o kafka connect"
duracao: "11:28"
status: transcrita
conteudo_id: 13446
video_id: "053a0ce6-9c27-4d39-970a-420f417d23e9"
temas: []
---

# Configurando o kafka connect

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [CDC event processor](f335-m20-cdc-event-processor.md)

← [Job de refresh client authentication](../m19-client-authentication-job/f335-m19-a01-job-de-refresh-client-authentication.md) · [Implementando kafka listener](../m20-cdc-event-processor/f335-m20-a02-implementando-kafka-listener.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, na aula de hoje a gente vai começar o módulo que é o de CDC da tabela de event do nosso Subscription Service. Então, é um dos módulos que dá dinamismo à nossa aplicação, porque agora a gente começa a ver os eventos sendo registrados lá na tabela e a gente recebendo esses caras aqui e eu gostaria de começar explicando que eu atualizei e passei todos os meus Docker files para o CodeFlix Infrastructure Java lá no repo oficial da DevFullCycle então se você quiser todos esses meus arquivos de Docker que me ajudam a fazer a gestão dos containers, já está aqui atualizado e eu até granularizei alguns dos recursos, porque, por exemplo, o MySQL estava dentro do admin do catálogo, mas agora não faz mais sentido, já que a gente usa o MySQL no admin e usa o MySQL no subscription.

**[01:06]** Quer dizer, até faria sentido, se você pensar que microserviços, cada um deveria ter o seu próprio banco isolado, então até faria sentido, mas como é ambiente local, não faz muito. A gente vai reutilizar os MySQLs, então por isso eu preferi separar. A mesma coisa para o Kafka Connect, a mesma coisa para o Filebit. eu preferi separar. A mesma coisa para o Kafka Connect, a mesma coisa para o Filebit. Então, eu deixei mais granular e também atualizei aqui dentro do Kafka Connect, atualizei a versão do Debusion, que a gente estava usando na versão 1, e agora eu coloquei a versão 2 daqui, que é uma versão bem mais atualizada. E eu atualizei justamente porque eu tinha visto que ele estava ignorando algumas configurações. Então, por exemplo, aqui no subscription MySQL CDC, eu tinha configurado que eu só queria a tabela events. Mas ele não estava respeitando, estava pegando o CDC de todas as tabelas.

**[01:56]** E aí eu fui ver que a pergunta da versão estava defasada. Então, versão atualizada, tudo aqui bonitinho, e vamos rodar os nossos containers para começar de fato a brincar aqui no nosso nesse nosso modo então eu tô com o terminal aqui pronto já tá na pasta do codeflix inclusive né eu vou colocar o up eu vou subir na verdade eu não vou subir o elastik não vou subir o cáfrica conecta também então deixa eu ver se o casca é tem um caso para atingir ou subir esses esses recursos aqui nesta profile ele já vai fazer tudo pra mim aqui a brincadeirinha, no service selected pode ser o do connect talvez vamos ver se ele vai começar todos eles, é só o connect que ele não sub na configuração do profile correto, só tá no profile all. Então não tem problema, eu vou fazer o... eu vou subir ele na mão aqui e aí você mude o profile, crie, coloque o profile Kafka Connect aqui só pra não ter que mudar, comitar etc etc. Mas depois eu ajusto pra vocês. Então, ó, tô subindo aqui, deixa eu ver se já tá tudo... Opa, não deu play?

**[03:31]** Dá play. Beleza, subindo. KeyCloak, KeyCloak também tem que dar play. MySQL, Rabbit, Show de bola. Opa, KeyC QCoke tá com algum problema aqui? Feature support, ixi, o QCoke deu algum BO aqui, deixa eu deletar o QCoke e subir de novo então. Vamos rodar aqui, só o QCock. Vamos ver se agora ele vai. É, não foi, então eu vou ter que deletar. Pera aí, eu vou...

**[04:25]** Vamos arrumar, eu vou arrumar ele aqui. Cadê? Key Cloak, essas imagens, as imagens tá tudo bem. Aqui... Key Cloak, Key Cloak... Hum, vai ser difícil achar, pera aí. Cadê Key Cloak, aliás... hum, vai ser difícil achar peraí, cd cloak, ls ah tá eu vou ter que apagar o o .docker, cd.docker ls ah não, peraí acho que eu já sei porque ele tá dando pau eu fiz o copy aqui, e aí acho que já sei porque ele tá dando pau eu fiz o copy aqui e acho que não fiz correto cp deploy fc3 codeflix.docker cp-r para dev full site fc3codeflix.docker cd devfulcypherc3codeflix ls-la Agora talvez vá, vamos ver.

**[05:47]** Vou fazer o updoke coke de novo. Eu acho que tinha um cache problemático aqui. Vamos ver. Hum, não, não foi. não tem problema eu deixei as de problema que eu fazer vou apagar então este rms.docker.qclk ls.docker Clear. Então o que eu vou fazer? Eu vou rodar o Qclk de novo, ó.

**[06:34]** Aqui mesmo. Tem cache, então ele vai subir como se fosse uma nova instância e aí lá no próprio repositório eu já deixei pronto como fazer a migração de um real existente que eu já deixei meio configuradinho bonitinho, então aqui facilita para quando esse tipo de coisa acontece keycloak, agora ele está de pé, então keycloak, beleza, ele já está de pé o que eu vou fazer, eu vou dar um exec no container para dar um import então é isso que eu tenho que fazer, basicamente. Logger cp pra dentro de temp e o id do do container. Então, vamos lá. cd keycloak ls e aí aqui eu tenho que pegar só o id do container que é deixa eu ver se dá pra ver por aqui, não dá pra ver por aqui, então pera aí, software ps, cadê, aqui, esse é o id do container, então copiou, agora eu vou dar um, vou entrar dentro do container, só que usando esse ID correto, e aí eu vou executar a migração do Helm que eu coloquei ali. E ele basicamente sobe de novo, e aí show de bola.

**[08:08]** Então, exit, clear. Esse aqui... Posso até fechar essa aba. Nem sei se eu preciso executar o kick-off de novo, deixa eu ver. admin, admin. É? Deixa eu ver. admin admin É, talvez eu precise. Então aqui no QCoke Eu vou pausar ele e vou subir de novo. Show de bola, vou dar um refresh. Admin, admin. E agora já tem aqui o nosso bom e antigo Helm. Como eu tive que importar de novo, algumas coisas talvez não vão estar 100% configuradinhas.

**[09:00]** Mas não tem problema. Não é o foco da aula. Até gastamos mais tempo do que deveria aqui. Mas de qualquer forma, já aprenderam a ganhar mais habilidades com o nosso querido arquivinho aqui. Então a gente já tem tudo de pé. O Kafka, o Kafka Connect, o Cloak, o MySQL. Agora o que a gente precisa fazer na verdade é terminar o setup do Kafka Connect. Se a gente entrar inclusive ali no navegador, localhost clusters, vamos ver os clusters do Kafka e ver o que tem configurado nele, tem um connect configurado e tem o do subscription e tem o do admin. Na verdade eu já tinha o do subscription, mas o que a gente precisa fazer?

**[09:46]** Dentro aqui de assinatura eu coloquei uma pastinha cdc, mysqlsrc aqui, que é o que está também no repositório. Se a gente for lá no repositório, aqui dentro de subscription, cdc, é basicamente isso aqui. Só que na verdade é só config, tá vendo? Eu peguei e copi copia isso aqui só confie cola aqui e aí a rota é put o cdc e agora até dá um frente aqui pra mostrar então está enviado e é é isso aí tem um cara novo aqui que eu mexer nas configurações eu dei uma encurtada em algumas configurações e até já configurei para ele fazer skip de operations automaticamente então eu estou skipando essas operações T, U, D update, se não me engano delete e o T agora eu não lembro, é uma palavra interna lá porque a gente só quer as operações de insert, quando eu inserir um novo evento quando eu faço o update de um evento marcado como processable true ou false, a gente não quer essa novidade, a gente quer só novas novidades, de novos eventos e é por isso que eu estou usando esse carinha, e eu acho que aqui nem tem isso, então depois eu até tenho que atualizar ali, mas topic prefix é só isso que eu tinha sonado de extra, se não me engano mas é isso, então, ó, nosso MySQL, é, Café Connect já tá funcionando, temos aqui os nossos tópicos ó, subscription subscription event né, o tópico de novos caras, e então o nosso setup já tá feito é isso, espero que vocês tenham gostado vejo vocês na próxima aula

---

← [Job de refresh client authentication](../m19-client-authentication-job/f335-m19-a01-job-de-refresh-client-authentication.md) · [Implementando kafka listener](../m20-cdc-event-processor/f335-m20-a02-implementando-kafka-listener.md) →
