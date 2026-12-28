---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Workflows"
aula: 2
titulo: "O grafo do workflows"
duracao: "05:09"
status: transcrita
conteudo_id: 18566
video_id: "aef28877-faf1-492c-95f6-d1a8797a8f6d"
temas: []
---

# O grafo do workflows

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Workflows](fc10-m05-workflows.md)

← [Introdução aos workflows](../m05-workflows/fc10-m05-a01-introducao-aos-workflows.md) · [Primeiro exemplo com workflow](../m05-workflows/fc10-m05-a03-primeiro-exemplo-com-workflow.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos falar sobre o grafo do ADK. Nós dizemos que o grafo é a estrutura base. Precisamos definir os nós. Então, vai acontecer um fluxo de trabalho do início ao fim. Então, todo o workflow começa no start. Não é apenas um nome genérico. Na hora que nós fazemos a definição do workflow, vai ter um nó chamado de start. Porque na hora de definir, nós podemos definir no array como vai ser o grafo, nós não vamos desenhar, vai ser em programação mesmo. Eu não tenho uma ordem para definir as coisas, então o start pode estar aqui nessa linha. O que acontece é que na hora que ele vai montar, ele vai ver onde está o start, ele sabe que começa dali. E aí depois ele vai montando o grafo.

**[00:53]** Então tudo é um nó. Depois que eu começo, eu vou ter o próximo nó. E o conceito de nó abrange várias estruturas. O nó pode ser um agente, como nós já mais que sabemos aqui durante a disciplina, pode ser uma tool, que também nós criamos, pode ser apenas uma function code, que não é uma tool, é uma função com comportamento mais básico, ou até um human input, ou seja, o... vai cair para um usuário que esteja interagindo com a gente e ele tem que enviar alguma coisa.

**[01:44]** Então é assim, nós vamos definindo os nós de acordo com a nossa necessidade. Se eu quero algo não determinístico, é a gente. Agora, todos os outros três vão ser determinísticos. A função e o function code, ou melhor, a tool e o function code, nós vamos definir... com programação. Nós vamos criar aquele processo linear. Já o human input é como se fosse aquele tool confirmation, mas que nós não estamos querendo confirmar algo, mas pedindo mais uma informação ou informações para o usuário. Então, depois que isso aqui acontece, nós podemos ter um roteamento disso para outros nós.

**[02:37]** E a partir disso, o nosso grafo vai se tornando complexo. Então, vamos imaginar que aqui eu já tenho um outro nó, aqui eu tenho outro nó, e aqui eu tenho outro nó. E aí o grafo vai acontecendo. Em algum momento, vai se chegar ao final do grafo. Eu posso ter três caminhos e três finais. Dois finais ou N finais, conforme eu queira. Quando um nó executa... nós vamos ter o que chamamos de roteamento. Então é roteado o caminho para o workflow saber que se acontecer tal coisa, ele tem que vir para cá, ou para cá, ou para cá, tem esse roteamento.

**[03:33]** E aí nós criamos um nó também de roteamento, aqui no meio desse processo. Nós vamos entender isso ali no código, mas aqui já fica bem claro. Também, cada nó... que vai ser executado, ele produz um resultado e passa para o próximo. Então, ele passa o resultado para esse próximo aqui e Esse próximo passa o resultado para os outros. Então, sempre um nó, ele recebe como parâmetro a saída do outro nó. Então, seja o agente, tool, function code e human input, esse nó, esse aqui vai receber o que o outro processou. E assim vai indo... A qualquer momento que a gente quiser também quebrar o grafo, chegou em alguma condição aqui, eu quero retornar uma resposta para o usuário, acabou. Não tem problema nenhum. Então, o grafo pode ser tão complexo ou tão linear conforme for necessário. Então, a questão de determinar um bom workflow é conhecer as limitações, porque algumas coisas nós não podemos fazer.

**[04:45]** algumas coisas podem causar um comportamento inesperado no conjunto do agente e da LLM. Então, assim, nós vamos ser os orquestradores do fluxo de trabalho. E aí nós vamos construir isso para o nosso agente de Ticket Resolution.

---

← [Introdução aos workflows](../m05-workflows/fc10-m05-a01-introducao-aos-workflows.md) · [Primeiro exemplo com workflow](../m05-workflows/fc10-m05-a03-primeiro-exemplo-com-workflow.md) →
