---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Encoder de Vídeo com Go Lang - Codeflix"
modulo: "Iniciando Microsserviço"
aula: 3
titulo: "Entendendo Go Mod"
duracao: "07:21"
status: transcrita
conteudo_id: 6006
video_id: "d0c1b9ac-fd67-46fe-9dec-7eb0a64afbbe"
temas: []
---

# Entendendo Go Mod

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Encoder de Vídeo com Go Lang - Codeflix](../f333-encoder-de-video-com-go-lang-codeflix.md) › [Iniciando Microsserviço](f333-m04-iniciando-microsservico.md)

← [Dockerfile](../m04-iniciando-microsservico/f333-m04-a02-dockerfile.md) · [Criando entidades](../m04-iniciando-microsservico/f333-m04-a04-criando-entidades.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora que a gente já tem o Docker rodando, tudo funcionando bonitinho, a gente vai começar a criar a estrutura do nosso projeto. Mas pra isso, eu tenho que te ensinar uma paradinha que é extremamente simples, mas extremamente útil aí pra você começar a trabalhar no seu projeto Go. Então o que eu vou fazer aqui primeiramente? Eu vou criar a pasta aqui do nosso projeto, que é o encoder aqui, legal? Todos os arquivos do nosso projeto vão estar aqui, eu só estou deixando esses camaradas de fora ou outras pastinhas que a gente vai criar eventualmente, mas o grande ponto é que o nosso encoder está aqui. O grande ponto também é que a gente vai utilizar dependências externas pro nosso projeto.

**[00:48]** A gente vai ter que fazer o esquema de upload pro GCP, a gente vai ter que fazer várias paradas, a gente vai ter que utilizar o RabbitMQ, então a gente vai utilizar várias bibliotecas externas, legal? Mas pra gente conseguir controlar as dependências, as versões dessas bibliotecas externas, a gente vai utilizar uma ferramenta extremamente útil que é chamada de GoMod, legal? O que o GoMod faz principalmente para a gente? Ele consegue, na realidade, gerenciar todas as versões do que a gente está utilizando, legal? Ele é muito fácil de ser utilizado e eu quero mostrar pra você agora aqui na prática pra que você não fique perdido e pra você ver também como que a gente vai trabalhar daqui pra frente também. Beleza? Então eu tô aqui dentro dessa pasta encoder.

**[01:34]** Legal? Então eu vou entrar aqui... Opa! Pasta encoder aqui pra mim. E dentro dessa minha pasta encoder, o que que eu vou fazer primeiramente? Eu vou codar um comando aqui chamado de go mod init e o nome do meu módulo, que vai ser encoder, legal? Lembrando, se você for compartilhar o seu projeto no GitHub, fazer qualquer coisa desse tipo, o nome do seu módulo normalmente pode ser github.com, barra o seu repositório, etc, depende de como você vai trabalhar. barra o seu repositório, etc. Depende de como você vai trabalhar. O nome do meu módulo aqui, eu estou chamando ele de encoder. E nesse momento, ele vai criar aqui, criando um new, aqui, go.mod, aqui, module encoder. Se você olhar aqui, deixa ele sincronizar aqui, na minha ideia, porque eu criei na linha de comando, ele vai criar um arquivinho chamado go.mod. E esse arquivinho, no final das contas, ele é extremamente simples.

**[02:27]** Olha só como é que ele fica. Aqui ele vai colocar o nome do módulo que a gente criou, e aqui, nesse nosso caso, a versão do Go que a gente está utilizando. Daí você deve estar pensando, poxa Wesley, mas pra que serve isso no final das contas? Não era pra gerenciar as dependências? Sim, com certeza. E eu vou mostrar isso agora para você. Essa parada funcionando de uma forma mais prática. Olha só que interessante. Eu vou agora aqui criar um novo arquivo aqui. O nome desse arquivo vai ser main.go. Eu vou mudar o pacote dele para main. Para eu ter a minha função main. Eu vou colocar func main aqui para main. Bonitinho. Imagina que eu quero trabalhar com logs. Eu já deixei até tudo no esquema aqui para vocês, galera.

**[03:18]** Eu quero pegar um esquema de log e colocar aqui para esse sistema rodar, para ele fazer os logs aqui do meu sistema. Mas para que isso possa acontecer, eu quero utilizar esse pacote aqui pra mim. Legal? Que é esse camarada aqui, ó. Beleza? Esse Logros aqui pra gente. É um pacote super famoso pra você trabalhar com logs aqui. Então, o que eu vou fazer, simplesmente, eu vou dar um import aqui pra mim import e vou colocar esse camarada aqui legal e agora o que eu posso fazer também posso colocar um logzinho aqui na frente para identificar esse camarada agora você deve estar pensando aqui poxa mas pra que que serve isso que eu acabei de fazer? Qual é a diferença disso aqui em relação pra eu utilizar o GoMod?

**[04:10]** O que isso tem a ver? Olha só, galera. Se você olhar isso aqui pra mim, e eu até mesmo colocando aqui na minha IDE, ele tá querendo dar um GoGet, que é a ferramenta padrão que a gente usa pra pegar as nossas dependências. Legal? Deixa eu ver se eu consigo fazer uma configuraçãozinha aqui na minha IDE. que é a ferramenta padrão que a gente usa para pegar as nossas dependências. Legal? Deixa eu ver se eu consigo fazer uma configuraçãozinha aqui na minha IDE. Eu vou dar aqui realmente um enable aqui para mim. Deixa ele dar dessa forma mesmo, não tem problema. Deixa eu ver se eu consigo dar um sync. Se eu não conseguir dar um sync na minha IDE, olha só o que eu vou fazer aqui. Eu vou dar um gorun main.go. E quando eu rodar isso, você vai perceber que ele vai começar a baixar as dependências aqui pra mim.

**[05:00]** E aí ele vai rodar o programa com essas dependências baixadas. Legal? Então eu vou dar um enter aqui pra mim. Prontinho. Ele rodou aqui pra mim, provavelmente a minha máquina já devia ter essa dependência. Mas se você olhar agora aqui o go.mod, olha só o que apareceu aqui pra mim, que eu já tinha, que eu tenho agora essa dependência indireta para eu conseguir trabalhar. Ou seja, todas as vezes que alguém for utilizar, aqui ele já sincronizou, tá? Atualmente para você ver não está mais vermelhinho. Todas as vezes que você baixar esse projeto, qualquer pessoa baixar e rodar, automaticamente, se ele não tiver esse camarada aqui, simplesmente o que ele vai fazer? Ele vai conseguir baixar automaticamente essa dependência exatamente na versão que eu estava utilizando também.

**[05:52]** Então a partir de agora, qualquer pacote que a gente for utilizar simplesmente não vai ter mais problema. A gente coloca aqui o pacote que a gente quer utilizar e automaticamente o Go vai fazer o download para a gente e a gente não mais se preocupa em dar Go Get, a gente não se e automaticamente o Go vai fazer o download pra gente e a gente não mais se preocupa em dar Go Get, a gente não se preocupa mais com as versões porque ele trabalha com tudo isso aí pra gente. Beleza? E aqui tá, né, o info, né, something not worth happen, né, que foi o exemplo que a gente pegou aqui desse nosso pacote. Então era isso que eu queria te passar, tá? Agora a gente tem já o nosso main.go,.sum basicamente mostra todas as dependências, as sub-dependências e etc.

**[06:53]** que ele precisou para conseguir rodar esse pacote. Então está aqui todas as dependências, ele dá um lock ali no seu arquivo para garantir que todas as dependências estão sendo cumpridas exatamente para aquela versão funcionar. Agora eu acredito que a gente está pronto para começar a criar os arquivos que a gente precisa para trabalhar no nosso projeto. Beleza? Um grande abraço para você e até o nosso próximo vídeo.

---

← [Dockerfile](../m04-iniciando-microsservico/f333-m04-a02-dockerfile.md) · [Criando entidades](../m04-iniciando-microsservico/f333-m04-a04-criando-entidades.md) →
