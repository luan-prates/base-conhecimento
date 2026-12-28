---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Terraform"
modulo: "Módulos"
aula: 5
titulo: "Criando nosso cluster com Modules"
duracao: "08:35"
status: transcrita
conteudo_id: 7322
video_id: "67939c10-daf2-4f02-b9ae-86cfa3a0f8c3"
temas: []
---

# Criando nosso cluster com Modules

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Terraform](../f311-terraform.md) › [Módulos](f311-m04-modulos.md)

← [Finalizando módulos](../m04-modulos/f311-m04-a04-finalizando-modulos.md) · [Vendo resultado final](../m04-modulos/f311-m04-a06-vendo-resultado-final.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior, a gente finalizou os nossos dois módulos, o nosso módulo VPC e o nosso módulo do EKS. Lembrando que a gente pegou basicamente tudo o que a gente tinha feito e agrupou nesses módulos e quando um módulo precisa do dado do outro, a gente precisa exportar essa informação para que esse cara pegue. E a única forma de exportar essa informação é através do output. Então é basicamente isso que a gente fez. Nesse vídeo agora, a gente quer botar esse módulo que a gente fez para rodar e como que nós vamos fazer isso. Então, esse é o nosso grande ponto. Vamos nessa aí para a gente botar essa parada aqui para rodar. Primeira coisa, se você tentar rodar isso agora, isso aqui não vai funcionar. E o porquê que eu digo que não vai funcionar?

**[00:57]** Porque o terraform não sabe da existência desses módulos ainda. A única forma de você avisar ele é colocar terraform init. Quando você dá um init novamente, o que ele vai fazer? Ele vai inicializar esses dois módulos que a gente colocou aqui. E agora sim ele sabe da existência desses dois módulos. E é por conta disso que a gente vai fazer o nosso teste agora e botar esse camarada para rodar aqui na AWS. Então vamos lá. Eu vou simplesmente nesse momento rodar o terraform plan e vamos ver se ele vai dar algum erro aqui para a gente. Opa, ele não achou o nosso cider block nas nossas variables.

**[01:47]** Então vamos aqui, variables, eu vou colocar aqui esse cara aqui e eu vou colocar o nosso cider block aqui. Show de bola. Vou encerrar aqui e vamos ver agora se ele vai. Estou dando um plan. Bom galera, aparentemente tudo que a gente fez aqui está planejado. Ele não deu nenhum erro. Então vamos ver se esse camarada vai começar a criar. Como você já deve saber, demora um bocadinho, mas a gente vai colocar no outro vídeo. Então vou colocar terraform, apply, menos menos, auto, approve. E agora ele começou a funcionar galera. Olha só que maravilha. Se a gente pegar tudo que ele está fazendo agora, ficou muito mais fácil. Eu acredito. Quem vai olhar e quem vai utilizar esses nossos dois módulos vai falar, agora sim a parada ficou simples. Porque ao invés de eu sair criando um monte de coisa, esse cara usa esses nossos dois módulos. E uma vez que ele usou esses dois módulos, basta simplesmente ele pegar essas informações e agrupá-las aqui num único arquivo. E daí a gente vai ficar muito feliz e muito contente com isso. Um ponto importante

**[03:29]** também para você saber, vai demorar um tempinho e eu não vou esperar porque demora mais de 15 minutos para ele criar, mas um ponto importante que eu queria falar aqui para você é o seguinte. Como que eu publico essa parada aqui no terraform? Wesley, eu quero ter meu próprio módulo aqui no terraform. Se você olhar aqui no próprio site do terraform, ele ensina como que você faz para publicar. Se eu clicar em publicar módulo e logar com meu github, o que ele vai pedir aqui para você no final das contas? Ele vai pedir que você suba o seu módulo num repositório público. Ele vai pedir um arquivo de readme.

**[04:21]** Deixa eu colocar aqui, how to publish terraform módulo. Eu já tinha entrado aqui, já tinha separado aqui. E ele fala, qualquer pessoa pode publicar. O que você vai precisar fazer é criar um módulo, vai ter que estar público no github, o nome do repositório vai ter que estar como terraform, o nome do provider, que nesse caso seria AWS, e aqui o nome do seu módulo que você vai conseguir trabalhar. E aí o que vai acontecer? Você vai colocar descrição, você vai seguir esse padrão aqui para trabalhar com as versões e para publicar você vai em publish, loga no seu github, passa a informação do seu repositório e ele automaticamente vai gerar a documentação para você e qualquer pessoa vai poder utilizar o seu módulo aí de terraform. Então eu acho que isso aí é um dos pontos mais importantes aí para você conseguir trabalhar. Então é simples você publicar e eu acredito que uma vez que você faça isso, qualquer pessoa vai utilizar. Então essa que é a grande pegada. Obviamente para muitas, mas muitas situações mesmo, você na sua empresa não vai querer essa parada pública. Então aí vai depender de como que você vai trabalhar.

**[05:44]** O grande ponto é que sim, você pode publicar o seu próprio módulo aí utilizando o terraform. Maravilha galera, maravilha, show de bola? Então vamos ver como é que está o nosso serviço aqui. Opa, ele deu um errinho aqui em relação ao log group. Galera, o que acontece é o seguinte, esse erro já tinha acontecido uma vez comigo. O que foi esse erro? Quando o terraform, eu criei um momento aqui a informação com terraform, eu dei um destroy, eu acho que no momento que eu estava dando um destroy, eu acho que deu algum problema e o que aconteceu?

**[06:31]** O meu log group que foi criado, ele deu ruim, não funcionou. Então ele tentou criar algo que já existia. Então enquanto isso está acontecendo, olha como é que é importante aqui. Eu vou colocar um terraform, destroy, para ele destruir tudo o que ele fez até agora. Vou dar um yes. E uma coisa que eu vou ser super transparente aqui para vocês, tá galera? O seguinte, obviamente a gente não vai ver até o fim o processo de criação aqui, porque senão ele demora 15 minutos, mas se der qualquer erro, eu grito para vocês e falo qual foi o erro, porque eu quero que vocês tenham a mesma sensação que eu tive.

**[07:27]** Então cadê o nosso queridíssimo amigo aqui, EKS, o log group aqui. Esse cara já estava criado na minha AWS, então é por isso que ele deu ruim. Então eu vou chamar EKS terraform cores. Estou chamando aqui, somente para a gente saber. E aqui não vai ter jeito, vou ter que dar um apply novamente e ele vai começar tudo de novo, de novo. Mas perceba que antes de ele começar tudo de novo, eu preferi dar um destroy, só para garantir que vai estar liso, você não precisaria em tese, ele ia ver o que já tinha feito e tudo mais, mas eu preferi dar um destroy. Vai demorar alguns minutinhos, se der algum erro, eu gravo um vídeo especificamente, somente para falar, olha, deu erro aqui, estou acertando isso e agora vai funcionar. Show de bola? Um grande abraço para você, tudo de bom e até o nosso próximo vídeo.

---

← [Finalizando módulos](../m04-modulos/f311-m04-a04-finalizando-modulos.md) · [Vendo resultado final](../m04-modulos/f311-m04-a06-vendo-resultado-final.md) →
