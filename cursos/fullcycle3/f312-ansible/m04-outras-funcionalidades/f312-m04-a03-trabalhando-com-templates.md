---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Ansible"
modulo: "Outras funcionalidades"
aula: 3
titulo: "Trabalhando com templates"
duracao: "06:50"
status: transcrita
conteudo_id: 7387
video_id: "0fc69bb1-c887-48c1-963f-dc266330b8d9"
temas: []
---

# Trabalhando com templates

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Ansible](../f312-ansible.md) › [Outras funcionalidades](f312-m04-outras-funcionalidades.md)

← [Rodando npm remotamente](../m04-outras-funcionalidades/f312-m04-a02-rodando-npm-remotamente.md) · [Criando service para nossa app](../m04-outras-funcionalidades/f312-m04-a04-criando-service-para-nossa-app.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior a gente rodou o npm, a gente fez a instalação, tudo certinho desse cara, e a gente agora copiou o nosso index.js para a nossa pasta files. Por quê? O que a gente imagina? Que a gente vai fazer o upload desse index.js para essa nossa pastinha file aqui, para a gente copiar igual a gente fez com o nosso querido package.json. Isso é o mais natural da gente fazer. Mas e se a gente quisesse alterar alguma coisa ou outra nesse arquivo.js em tempo de execução, na hora que a gente fosse instalar? Vou dar um exemplo para você. E se eu quisesse mudar o que está aqui, hello full cycle, por um outro valor que eu posso definir em algum outro lugar. Como se isso aqui fosse uma variável, por exemplo. Sim, eu consigo fazer isso. Isso é uma das coisas mais legais. O Ansible, ele trabalha com o Python e ele utiliza um template muito famoso do Python, chamado de Jinja2. Esse camarada permite a gente trabalhar ali com templates e tudo mais. Então, olha só o que eu vou fazer. Eu vou, ao invés de colocar o nosso index.js aqui no files, eu vou colocar esse cara aqui dentro de templates. Arrastei ele dentro de templates, agora aqui pra mim. E uma vez

**[01:41]** que ele está arrastado dentro de templates, eu vou colocar assim, e se eu quisesse mudar o que está escrito aqui, por exemplo. E eu posso fazer isso. Como que eu posso fazer? Primeira coisa, só para a gente saber que a gente está falando de templates, eu vou dar um rename aqui. Eu vou colocar um .j2 que é a linguagem de template aqui. E aqui esse hello full cycle, adivinha só o que eu vou fazer? Eu vou mudar esse cara aqui pra hello full cycle, um nome de uma variável qualquer. Eu poderia colocar greeting, eu vou deixar hello full cycle, só pra gente saber que foi a partir daí que a gente quis fazer qualquer tipo de alteração. Então agora, se você perceber, isso aqui pra gente é uma linguagem de template comum, que no final das contas vai virar um arquivo .js. Agora que eu tenho essa linguagem de template aqui, o que eu posso fazer? Eu posso pedir para que o valor que esteja aqui, seja substituindo o valor de uma variável. E aonde que eu guardo as minhas variáveis? Dentro desse vars. Então dentro desse var, agora aqui, olha só que interessante que eu vou fazer. Eu simplesmente vou colocar minha variável aqui, hello full cycle, e aqui eu vou trocar para o meu hello full cycle com três exclamações aqui pra mim. Então qual que é a ideia? A ideia é que quando o

**[03:22]** Ansible for copiar esse cara, ele substitua isso aqui pelo valor que está nessa minha variável. E daí a gente está super feliz. Então essa que é a nossa ideia. Será que funciona isso que a gente vai fazer? Vamos ver. Então vamos lá. Primeira coisa, como que eu copio esse arquivo aqui? Eu preciso copiar esse arquivo. Então para copiar esse arquivo de template, na realidade ele funciona basicamente a mesma coisa como o do copy. Então eu vou colocar aqui o name, dois pontos, e eu vou colocar a copyindex.js. E agora aqui tem uma diferença. Ao invés de ser copy aqui, eu vou chamar esse cara de template. E aqui eu vou deixar o index.js como source, e é o index.js.ninja2, e o destino é app.index.js. É aqui que eu quero que ele vá. Bacana?

**[04:29]** Então em tese agora, quando ele copiar esse index, a partir de um template, ele vai substituir a variável var, pela nossa variável de template, e vai deixar esse cara como index.js. Vamos ver se isso funcionou ou se eu só estou de conversinha aqui pra vocês. Vamos lá. Então ele vai rodar todas aquelas etapas, ele vai deixar como verdinho. Create app, copy package, executar o npm install, o copyindex, e ficou amarelinho. Então quer dizer que esse copyindex em tese funcionou. Vamos entrar lá no server pra ver. Eu vou dar um cat app.index.js, e se você olhar aqui, foi substituído pelo meu hello full cycle com três exclamações.

**[05:25]** Olha só que maravilha, meu povo. Essa parada funcionou mesmo. Então olha só que interessante, se você perceber todas as vezes que a gente está trabalhando com o Ansible e utilizando essas nossas roles, isso aqui vai facilitar demais a nossa vida, porque eu consigo subir templates, eu consigo subir variáveis, mas lembrando, você não vai fazer o deploy no dia a dia de uma aplicação desse jeito, senão você teria que substituir todas as aplicações, não faz sentido. Eu só estou colocando isso aqui para exemplificar. Normalmente o que você altera? Configurações de servidor, configurações de ambiente, coisas desse tipo, mas de forma geral você não vai colocar o índex da sua aplicação. Só estou querendo deixar isso aqui como exemplo pra você ver qual que são as funções que você consegue utilizar, as diferenças entre você copiar um arquivo, copiar um template, aí no template, no final das contas, ele vai utilizar as variáveis e assim vai indo. Maravilha? Nosso próximo passo aqui também é fazer com que o Nginx receba as solicitações dessa nossa aplicação, a gente quer rodar essa nossa aplicação e a gente quer deixar essa nossa aplicação rodando quando ela subir, como se fosse um serviço qualquer.

**[06:44]** Legal? Então vamos fazer isso nos próximos vídeos. Um grande abraço e é isso aí!

---

← [Rodando npm remotamente](../m04-outras-funcionalidades/f312-m04-a02-rodando-npm-remotamente.md) · [Criando service para nossa app](../m04-outras-funcionalidades/f312-m04-a04-criando-service-para-nossa-app.md) →
