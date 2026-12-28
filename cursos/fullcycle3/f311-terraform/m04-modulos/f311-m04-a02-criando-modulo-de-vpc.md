---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Terraform"
modulo: "Módulos"
aula: 2
titulo: "Criando módulo de VPC"
duracao: "05:44"
status: transcrita
conteudo_id: 7319
video_id: "f894775b-4f6d-4dfd-af88-23c65aba38a1"
temas: []
---

# Criando módulo de VPC

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Terraform](../f311-terraform.md) › [Módulos](f311-m04-modulos.md)

← [Introdução aos módulos](../m04-modulos/f311-m04-a01-introducao-aos-modulos.md) · [Iniciando módulo do EKS](../m04-modulos/f311-m04-a03-iniciando-modulo-do-eks.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai iniciar aqui a nossa jornada com módulos na prática e a gente vai pegar tudo que a gente fez até agora e converter isso pra módulos. Então bora aí, vamos lá nessa jornada com a gente. Galera, olha quanta coisa aqui que a gente vai trabalhar e a gente vai correr aqui pra gente conseguir transformar isso pra módulos, legal? E isso realmente vai ser uma tarefa bem interessante. Então, primeiramente, somente pra você se organizar aqui, tá? No nosso Git, eu criei um branch aqui chamado Modules pra você trabalhar. E se eu colocar aqui, Git Checkout, quer ver?

**[00:47]** Git Branch, eu criei o Resources, apenas o Resources que é em relação às aulas anteriores. Beleza? Apenas pra você se organizar aí. Maravilha? Então, galera, a primeira coisa que a gente tem que pensar em relação a quando que a gente vai trabalhar com módulos é quando a gente tem diversos conjuntos de resources. Então o que acontece? Quando eu tenho muitos resources juntos, vale a pena eu criar um módulo. O que não vale a pena é que se eu tenho apenas um resource, não faz sentido eu trabalhar com um módulo. Então a primeira coisa que eu vou fazer aqui, eu vou criar um folder aqui chamado Modules, legal? E dentro de Modules, eu vou criar um outro folder aqui chamado de VPC. Olha só que interessante. VPC. E a gente vai criar um módulo agora aqui que vai criar toda a nossa VPC, configurar nossa subnet, etc, etc.

**[01:38]** Legal? Então vamos fazer assim. Esse nome poderia até ser um nome meio que diferente. Mas eu vou chamar de VPC, mas a gente sabe que ele vai configurar a VPC, vai configurar subnets, internet gateway, toda aquela história que a gente estava querendo aqui. E para isso, o que eu vou fazer? Eu vou criar um arquivo chamado de main.tf, é onde eu vou colocar todos os nossos resources. Eu também, nesse caso, eu vou criar um arquivo também chamado de outputs.tf, que é onde a gente vai fazer o output dos resultados que a gente quer. E também eu vou criar um arquivo aqui chamado de variables.tf, que é onde a gente vai colocar todas as variáveis que a gente vai usar agora aqui.

**[02:26]** Legal? Então vamos lá, meu povo. Agora que a gente está aqui trabalhando main, outputs, variables e tudo mais, vamos pensar o seguinte. Eu vou chegar agora aqui e vou clicar duas vezes na VPC que a gente tinha. E aqui já dá pra gente começar a perceber alguns pontos importantes. Eu vou copiar tudo aqui do jeito que está em VPC e vou colocar nesse main aqui pra gente. Do jeitinho que está aqui, eu vou até remover esses comentários aqui pra gente. Porém, qual que é a diferença disso aqui que a gente está trabalhando? Nesse caso, por enquanto, tudo mesma coisa. Legal? Agora, olha só que interessante aqui pra gente. Se você olhar, eu estou utilizando uma variável aqui, certo?

**[03:12]** Então, o que eu vou fazer? Eu vou abrir aqui os nossos variables.tf que a gente tinha utilizado e vou copiar esse prefixo, porque a gente está utilizando esse prefixo no nosso módulo. Legal? Vou chegar agora aqui nesse nosso main.tf e vou ver se a gente está utilizando outra coisa. A gente podia até deixar isso aqui como variável também, mas eu vou deixar dessa forma aqui. Daí você escolhe, você pode melhorar. Internet Gateway, var prefix. Beleza? Eu estou utilizando aqui o AWS VPC. O resultado que está saindo desse resource, eu estou utilizando aqui abaixo. Tudo em ordem? Perfeito. Prefixo, prefixo.

**[03:58]** Aqui, galera, está tudo certinho aqui pra gente. Por enquanto, a gente não tem muito o que se preocupar aqui com esse módulo do VPC, porque no final das contas, ele acaba sendo muito, muito tranquilo. Agora, olha só que interessante. Em diversos momentos, a gente tem que usar a subnet que a gente criou ou qualquer coisa desse tipo. Por enquanto, o que a gente vai fazer? A gente vai deixar esse módulo desse jeito. E a gente vai começar a perceber que quando nós formos utilizá-lo, a gente vai precisar de algumas coisinhas interessantes aqui pra gente. Então, olha só que interessante. A gente já tem o nosso módulo. E o nosso output, por enquanto, está em branco.

**[04:44]** Quando a gente precisar dele, você vai perceber por que a gente está utilizando esse camarada aqui. Maravilha! Wesley, é só isso pra criar um módulo? Sim, a gente criou um módulo de uma forma muito fácil, muito tranquila. Vamos deixar esse cara aqui desse jeito. Vou fechar aqui o nosso arquivo VPC e vou até apagar o VPC daqui. Vou até apagar esse cara daqui porque a gente não vai usar mais ele. Nossa, Wesley, mas só isso pra criar esse módulo? Só! Por enquanto, sim. Por quê? Porque no próximo vídeo, a gente vai começar a criar um módulo do nosso cluster. E no nosso módulo, nosso cluster, a gente vai precisar pegar informações desse módulo que a gente acabou de criar pra usar nesse cluster.

**[05:37]** Então, a gente vai precisar trabalhar. Maravilha? Então, no nosso próximo vídeo, a gente continua. Vamos lá!

---

← [Introdução aos módulos](../m04-modulos/f311-m04-a01-introducao-aos-modulos.md) · [Iniciando módulo do EKS](../m04-modulos/f311-m04-a03-iniciando-modulo-do-eks.md) →
