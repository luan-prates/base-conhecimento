---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Compose para desenvolvimento"
aula: 16
titulo: "Docker compose override"
duracao: "09:59"
status: transcrita
conteudo_id: 14700
video_id: "4107abfd-ef6c-4af6-a892-ce31fc618d45"
temas: []
---

# Docker compose override

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Compose para desenvolvimento](f403-m04-compose-para-desenvolvimento.md)

← [Modo watch - parte 2](../m04-compose-para-desenvolvimento/f403-m04-a15-modo-watch-parte-2.md) · [Docker compose project name](../m04-compose-para-desenvolvimento/f403-m04-a17-docker-compose-project-name.md) →

## Transcrição revisada pela plataforma

Continuamos a passar aqui o nosso curso de Docker para desenvolvimento. Agora nós vamos ver um cenário que é muito comum, principalmente quando você está trabalhando com várias pessoas. Você criou o seu ambiente ali, todo mundo está utilizando, mas aí surge uma situação específica que você, ou mais algumas pessoas, precisam.

E vem a questão: eu vou alterar o docker-compose que já está ali, fazendo com que essa necessidade específica se espalhe para todo mundo? Isso, às vezes, pode ser ruim.

Então, vamos para o código para ver essa situação. Vamos supor que a gente tem aqui, nesse docker-compose de dev, a exposição de uma porta, por exemplo, para o banco de dados. Eu tenho a 3306 e, por algum motivo, você quer a exposição de mais portas. Você quer fazer um bind da 33060, o que normalmente é feito fazendo o bind para a 3306 também.

Mas antes já estava no commit dessa forma. Isso aqui é uma necessidade que você quer testar alguma coisa. Você não vai fazer essa modificação porque é uma necessidade sua. Mas como trabalhar com isso?

Quando a gente trabalha com docker-compose, nós podemos passar vários -f. Eu posso passar um -f do meu watch, do meu docker-compose.dev, do docker-compose.xpto e assim por diante. O que o docker-compose vai fazer é ler cada YAML e fazer um merge dessas configurações. E aí existem algumas regras envolvendo cada diretiva que está sendo usada ali dentro. Existem regras de precedência. Por exemplo, o que vem depois sobrescreve coisas iguais que vieram antes.

Mas, nesse caso, eu teria que ficar passando esse outro docker-compose também com -f. O comando vai ficando grande e isso não fica muito produtivo. Na verdade, não.

A gente pode criar, na raiz do projeto, um docker-compose.override.yml. Então, vamos replicar isso aqui para cá. Eu vou retirar essa parte daqui e vou manter só o banco de dados. Então fica ali o db. Vou tirar o phpMyAdmin e esses outros comentários também. Aqui eu só quero a questão da porta.

Eu só preciso declarar o que eu quero sobrescrever, porque o merge vai acontecer depois. Então, aqui eu quero a minha porta 33060 apontando para 3306.

Para a gente poder realizar o primeiro teste, eu vou pegar esse docker-compose de dev e tirar o dev do nome por enquanto. Vou explicar isso daqui. Beleza. Agora ele está com o nome convencional que a gente normalmente usa para os docker-compose.

Agora eu vou rodar apenas o docker-compose down, só para garantir que ele vai parar tudo que estiver rodando. E depois eu vou rodar o docker-compose up, para subir tudo do zero, certinho.

Vamos dar uma olhada aqui no Docker Desktop. Ele mostra ali as duas portas, então significa que a gente conseguiu fazer isso funcionar. Se você quiser ver pelo terminal, roda um docker-compose ps e você vai ver as duas portas que foram habilitadas.

Então, a gente conseguiu fazer essa transformação. O override funciona por padrão quando eu tenho um docker-compose.yml. Na verdade, ele verifica se existem quatro possibilidades de nome de arquivo: docker-compose.yml, docker-compose.yaml, compose.yml ou compose.yaml. Se existir qualquer um desses, o override funciona automaticamente.

Agora, quando eu especifico um docker-compose com -f, daquela forma, ele entende que você quer rodar exatamente o que você está passando. Nesse caso, o override não entra automaticamente. Aí você teria que passar o override explicitamente também.

Eu vou voltar aqui. Inclusive, eu vou falar disso com mais detalhe no próximo capítulo, mas já vou adiantar. Você pode pensar: poxa, mas aí vai ficar cheio de -f no comando. Ok, dá para fazer, mas não fica muito produtivo.

Uma alternativa é usar a variável de ambiente COMPOSE_FILE. Aí eu coloco nela o docker-compose.yml:docker-compose.override.yml. Eu posso exportar essa variável e, a partir daí, quando eu rodar apenas docker-compose up, ele já vai subir os containers considerando os dois arquivos automaticamente.

Aí fica bem mais simples de trabalhar.

Então, faço aqui um docker-compose up agora sim, porque tinha um outro rodando ali. Ele estava tentando subir usando a mesma porta e deu problema.

Mas veja só. Agora eu consigo simplificar. Existem várias variáveis para a gente fazer essa definição. Então o comando acaba ficando mais simples. Eu posso colocar o que eu quiser, mas o importante é o seguinte: a gente tem uma variedade enorme de combinações para nos ajudar. Claro que a gente vai manter os nossos arquivos separados aqui, mas eu posso fazer override.

Eu posso fazer override aqui e posso colocar também um volume. Então vamos supor que eu quero colocar aqui .docker/mysql/dbdata apontando para /var/lib/mysql. Vamos supor que o meu time não quer habilitar volume, mas eu quero habilitar um volume para poder desenvolver localmente. Possivelmente o time vai querer volume, mas às vezes não tem isso. Estou criando situações só para a gente ver como funciona.

Então agora ficou mais simples. Faço um down e, quando eu fizer um up novamente, inclusive é até bom criar a pastinha antes, mas ele vai acabar criando com root. Então eu faço um up aqui e está aí a pasta de dbdata.

E como eu falei que existe aquela regra de precedência, se eu tiver um volume apontando para a mesma pasta, ele vai sobrescrever. Então sempre faça um docker-compose config. Mas se você não estiver usando aquela variável do Compose, aquela variável que eu criei do COMPOSE_FILE, esse comando que eu vou colocar aqui você tem que fazer com -f.

Vamos supor que você tem docker1.yaml e docker2.yaml. Você faz o comando passando os dois e depois acrescenta o config. Mas dessa forma aqui, como eu estou em outro terminal, eu não vou ter a variável que eu tinha criado antes. Ela foi definida só naquele terminal. Se eu fizer um echo dela aqui, não vai ter nada.

Eu teria que fazer docker-compose -f docker-compose.dev.yml -f docker-compose.override.yml config. Ele vai devolver qual é a configuração final que vai ser usada. Então, olha só, ele vai acrescentar ali a questão do volume.

Então, às vezes, você pode acabar tendo informações parecidas em termos de porta, volume, variáveis de ambiente, espalhadas em arquivos diferentes. Você pode ter um comportamento inesperado. Lembre sempre: o que vem depois sobrescreve o que vem antes. Se eu passar algo depois do override, esse cara também sobrescreve, e dependendo do que você estiver fazendo, pode haver conflito.

São várias regrinhas ao longo das diretivas. Mas se a gente tivesse com aquela variável configurada também, que dá para fazer o VS Code sempre colocar ela nos terminais, você poderia rodar apenas docker-compose config para ver como vai ficar.

Esse comando eu vou explicar melhor no próximo capítulo, mas o override é uma ótima alternativa para você não ficar mudando o seu ambiente base, porque isso é muito ruim.

Então vamos seguir a nossa saga. É isso, e até a próxima.

## Transcrição

**[00:00]** Olá, beleza? Continuamos a passar aqui o nosso curso de Docker para desenvolvimento. Agora nós vamos ver um cenário que é muito comum, principalmente quando você está trabalhando com várias pessoas. Você criou o seu ambiente ali, todo mundo está utilizando, mas aí nasce uma situação específica que você ou que mais algumas pessoas precisam. E aí vem a questão de, ah, eu vou alterar o docker-compose que já está ali, fazendo com que essa necessidade específica se espalhe para todo mundo, isso às vezes pode ser ruim. Então vamos aqui para o código para ver essa situação. Vamos supor que a gente tem aqui nesse docker-compose de dev a exposição de uma porta, por exemplo, para o banco de dados, eu tenho a 3306, e por algum motivo você quer a exposição de mais portas, você quer fazer um bind da 3060, isso aqui é normalmente feito, fazendo o bind para 3306 também.

**[01:03]** Mas antes já estava no commit dessa forma isso aqui é uma necessidade que você quer testar alguma coisa você não vai fazer essa modificação porque é uma necessidade sua mas como trabalhar com isso? nós podemos criar um outro docker compose quando a gente trabalha com docker-compose quando a gente trabalha com docker-compose nós podemos fazer vários "-f's aqui eu posso passar um "-f do meu watch, do meu docker-compose 1.xpto e etc. então o que o docker-compose vai fazer é ler cada YAML e fazer um merge dessas configurações e aí tem algumas regras envolvendo cada diretiva que está sendo usada ali dentro.

**[01:51]** Tem regras de precedência, por exemplo, esse que está vindo aqui depois sobrescreve coisas que são iguais nesse aqui. Mas então, eu teria que ficar passando esse outro docker-compose também, "-f", é o tamanho que está ficando esse comando, vai ficar um pouco produtivo. Na verdade, não. A gente pode criar aqui, na raiz, um docker-compose.override.yml. Então, vamos replicar isso aqui pra cá e aí eu vou retirar essa parte daqui, eu só vou manter o banco de dados então fica ali o db vou tirar o phpMyAdmin e esses outros comentários também então aqui eu só quero Vou tirar o phpMyAdmin e esses outros comentários também.

**[02:50]** Então aqui eu só quero a questão da minha porta. Eu só posso declarar o que eu preciso, que vai ser feito o match depois. Então aqui eu quero a minha 33060, que vale 3306. Para a gente poder realizar o primeiro teste vou pegar esse docker-compose de dev e tirar o dev por enquanto, vou explicar isso aqui beleza então ele tá com o nome convencional que a gente sempre acaba criando os nossos docker-compose e agora eu vou rodar apenas, o docker-compose dá o primeiro só pra ele poder matar o que ele tinha aqui, se tinha alguma coisa. E agora eu vou rodar o up. Para ele poder subir do zero tudo bonitinho ali. Então vamos dar uma olhada aqui no...

**[03:39]** docker-desktop. Ele tem ali os dois bytes, então significa que a gente conseguiu fazer, né? Se você quiser ver o funcionamento aqui no terminal, roda ali o docker-compose-ps, está aqui as duas portas que foram habilitadas. Então a gente conseguiu fazer essa transformação. override, ele funciona por padrão quando eu tenho um docker compose yaml ou apenas, ele na verdade vê quatro arquivos ele vê se você tem um docker compose yaml ou yhm ou compose yaml ou yhm. Se você tiver algum desses quatro tipos de arquivos aqui, o override vai funcionar.

**[04:29]** Agora, quando eu coloco um Docker Compose Dev especificado com o "-f", daquela forma, ele considera que você está querendo rodar com o que você quer. Aí a gente tem que fazer exatamente com override ela. Tem que fazer exatamente dessa forma. Eu vou voltar pra cá. Inclusive eu vou falar disso no próximo capítulo, mas já vou adiantar sobre isso. Poxa, mas aí vai ficar menos f e tal. Ok. A gente consegue fazer, mas já vou adiantar sobre isso. Poxa, mas aí vai ficar menos f e tal. Ok. A gente consegue fazer, mas pode não ficar muito produtivo. Aí eu posso colocar aqui docker ou melhor compose file Aí eu coloco aqui o que eu quero o docker compose dev eml dois pontos docker compose override e emul essa variávelzinha aqui eu posso exportar ela e agora, olha só que legal faço docker compose up aí ele já subiu aqui os contenhos.

**[05:52]** Pra mim, vamos só ver aqui os logs que ele acabou não mostrando. Ou melhor, por isso que eu tava achando estranho. Ele não tinha... Foi nesse aqui que eu fiz o export, né? Então, faço aqui um docker-compose-up, agora sim, porque tinha um outro rodando ali, ele tava tentando subir com a mesma porta e deu rolo, né? Mas veja só, né? Agora eu consigo simplificar, tem várias variáveis pra gente poder fazer essa definição então o comando agora acaba sendo simplificado, eu posso colocar o que eu quiser mas o importante é assim a gente tem uma variedade enorme de combinações pra poder nos ajudar claro que a gente vai manter os nossos arquivos separados aqui, mas então eu posso fazer override, então olha só eu posso fazer override aqui posso colocar também um volume, então olha só eu posso fazer override aqui posso colocar também um volume, então vamos supor que eu quero colocar aqui .doc, mysql dbdeira, vai lá pro varlib mysql, vamos supor meu time não quer habilitar aqui um volume etc, mas eu quero habilitar um volume pra eu poder desenvolver localmente possivelmente o time vai querer um volume, mas às vezes não tem isso.

**[07:05]** Estou criando situações para a gente poder ver como que funciona. Então, aqui, agora ficou mais simples, faço um down, quando eu fizer um up novamente, inclusive é até bom criar a pastinha, mas que ele vai criar com root aqui. criar a pastinha mais que ele vai criar com root aqui então eu faço um up aqui aí tá aí a pasta de bedeira, né? e como eu falei que tem aquela regra de precedência das coisas se eu tiver um volume apontando aqui pra mesma pasta ele vai sobrescrever. Então, sempre faça um docker compose config, mas se você não estiver usando aquela variável ali do compose, aquela variável que eu criei do compose file, esse comando que eu vou colocar aqui, você tem que fazer com "-f", tá?

**[08:08]** Vamos supor que se você tem docker1.yaml, docker2.yaml, faça ele, depois acrescente o config. Mas dessa forma aqui, como eu estou no mesmo terminal, apesar que não, né? Eu estou em outro terminal, eu não vou ter a variávelzinha que eu tinha criado antes ela foi definida somente aqui deixa eu só pegar ela foi definida aqui se eu fizer um echo dela aqui não tem nada? então eu teria que fazer aqui docker compose menos f, aí eu aponto pro de dev, depois menos f de novo, depois pro override, aí eu faço o config. Ele vai devolver qual vai ser a configuração que ele vai rodar.

**[09:00]** Então olha só, ele vai acrescentar ali a questão do volume, né? Então às vezes você pode estar tendo informações que vão ser parecidas em termos de porta e volume, variáveis de ambiente também em outro lugar. Você pode ter um comportamento inesperado. Lembrar sempre, quem está depois do override sobrescreve o que está antes. Se eu estiver passando algo depois do override, esse cara sobrescreve o que está antes. Se eu estiver passando algo depois do override, esse cara sobrescreve também e dependendo do que você estiver fazendo, pode haver algum conflito. São várias regrinhas ao longo das diretivas aqui. Mas se a gente tivesse com aquela variável aqui também, que dá para fazer com que o VS Code sempre coloque ela aqui nos terminais, você pode fazer apenas docker-compose-config pra ver como que vai ficar também, esse comando eu vou passar no próximo capítulo mas o override é uma ótima alternativa pra você não ficar mudando o seu ambiente porque isso é muito ruim, né? Maravilha, pessoal então, vamos seguir a nossa saga, é isso aí e até a próxima

---

← [Modo watch - parte 2](../m04-compose-para-desenvolvimento/f403-m04-a15-modo-watch-parte-2.md) · [Docker compose project name](../m04-compose-para-desenvolvimento/f403-m04-a17-docker-compose-project-name.md) →
