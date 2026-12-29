---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Terraform Modules"
aula: 1
titulo: "Introdução"
duracao: "08:28"
status: transcrita
conteudo_id: 270
video_id: "066db82e-a399-422e-a57b-9705b0c45631"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Terraform Modules](dp12-m09-terraform-modules.md)

← [Projeto utilizando funções](../m08-momento-hands-on-03/dp12-m08-a01-projeto-utilizando-funcoes.md) · [Criando um módulo](../m09-terraform-modules/dp12-m09-a02-criando-um-modulo.md) →

## Transcrição

**[00:00]** Agora eu quero falar com você sobre um recurso que é importantíssimo no Terraform e que vai ajudar você a se diferenciar ainda mais no mercado DevOps, no mercado de profissional cloud, que é capaz de criar a infraestrutura de forma profissional. Eu vou falar com você sobre módulos no Terraform ou Terraform Modules. E para que serve o Terraform Modules? O que é isso? Quando a gente está criando um projeto de nuvem, um projeto que vai para um ambiente de produção, principalmente quando a gente fala em microserviços, quando nós falamos em sistemas de grande escala, a infraestrutura é complexa. Eu tenho ali, muitas vezes, bancos de dados, serviços de mensageria, cluster Kubernetes, máquinas virtuais para sistemas legados ou que estão ali em migração. Nós temos serviço de execução de containers, enfim, eu tenho uma complexidade grande. E o módulo vem justamente para ajudar a diminuir essa complexidade e criar mecanismos de reaproveitamento de projeto ou reaproveitamento de código.

**[01:10]** Quando a gente fala em desenvolvimento de software, reaproveitar código é uma boa prática. Então, o módulo vem justamente para isso. Se você é desenvolvedor de software, saca um pouquinho de programação, a ideia do módulo é muito similar, é muito parecida com a ideia de funções em programação, a ideia de métodos em programação orientada a objeto, porque com o módulo você vai encapsular uma parte da sua solução. Então, digamos que você está trabalhando num projeto que tem um setup de cluster Kubernetes. Você pode criar um módulo Kubernetes em que você vai chamar esse módulo para criar o cluster Kubernetes. Tudo referente a criar o cluster Kubernetes, setup inicial, projetos de monitoramento, se você quer instalar o Prometheus ou outros elementos, que a gente vai ver mais na frente como fazer isso com o Terraform e o Helm, tudo vai estar ali dentro.

**[02:11]** E aí você vai chamar esse módulo, criar ali toda a solução completa que você precisa de Kubernetes. E você pode fazer isso para diversos blocos da sua solução, como você vai ver aqui nesse módulo. Então, você vai sempre pensar em módulos para reaproveitar uma parte da sua solução, facilitando também a distribuição. A estrutura de módulos, basicamente, você vai ter um módulo raiz, que é o módulo principal. Inclusive, sempre que você está criando um projeto principal para criar sua infraestrutura, como a gente fez aqui algumas vezes, você já está criando um módulo que vai ser o módulo raiz. E você tem também os módulos filhos, o Tilled Models, onde você vai ter os submódulos para cuidar de especificamente uma parte e um bloco da sua solução.

**[03:05]** E dentro desse módulo filho, você pode ter também outros módulos. Você pode criar módulo dentro de módulo dentro de módulo para cada vez mais simplificar e reaproveitar os seus projetos. E como é que você trabalha essa ideia de utilizar módulos e saber o exato momento em que você vai utilizar um módulo. Pensa sempre em como você pode reaproveitar o seu projeto. Qual a parte do seu projeto que pode ser isolada e você pode criar uma caixinha preta ali para criar e recriar e reaproveitar aquela parte da sua infraestrutura. Se você identificar isso, cara, provavelmente aquilo ali é um módulo. Se você consegue pegar uma parte da sua infraestrutura e da sua solução e dá um nome só para aquilo, como por exemplo, Kubernetes Stack, WordPress Stack, como a gente vai fazer aqui, cara, você já pode criar um módulo para isso e reaproveitar no seu projeto. Então, vamos entender mais como é que se faz a estrutura de um módulo no Terraform e depois a gente vai fazer isso mais na prática.

**[04:12]** A estrutura de módulo no Terraform vai ser basicamente a mesma que a gente já está trabalhando. Porque, como eu já falei, inclusive, você quando está trabalhando com um projeto Terraform, você está criando ali sempre um módulo raiz. Então, resource, data source, output, variables, providers, tudo isso você também vai declarar em um módulo. Mas como a gente está criando algo que vai ser reaproveitado, que vai ser documentado também para poder ser utilizado por outras pessoas, inclusive a gente vai ver que dá para distribuir o módulo de uma forma muito eficiente, utilizando o próprio registro do Terraform e repositórios no GitHub ou até em Git privado, eu preciso documentar também esse módulo, porque nada mais é do que um projeto de infraestrutura que vai ser utilizado por outras pessoas.

**[05:09]** Então, eu também tenho que colocar arquivos README para documentar o projeto, botar ali a licença para entender se eu posso utilizar, quais são as formas de uso em relação à licença. Eu posso ter outros módulos, como eu disse, eu posso ter módulo dentro de módulo, dentro de módulo, dentro de módulo, para cada vez reaproveitar mais. E também é interessante ter exemplos de implementação. Eu vou colocar aí na tela, você já provavelmente já está vendo aí, como é que pode ser colocada essa estrutura de uma forma simples, onde eu tenho ali só os elementos com o readme ali, explicando mais ou menos o que é o módulo, e também um módulo completo, onde eu tenho o readme, eu tenho o main, tenho o variable, tenho o output, tenho outros módulos ali dentro, e aí dentro dessa pastinha modules, onde eu crio ali os outros módulos, eu tenho que colocar o nome desse módulo em diretório, pastinha, falei pastinha, mas dentro de diretórios, e aí você vai criando ali a hierarquia de diretórios do módulo e também os exemplos.

**[06:18]** Exemplo aqui como implementar de uma forma simples, como passar aqui com parâmetro de variáveis. Quanto mais você enriquecer a documentação do seu módulo, mais simples vai ser outras pessoas adotarem e implementarem o uso desse módulo. Como qualquer linguagem de programação. Quando você está criando um projeto com uma linguagem de programação e ela é bem documentada, aquele projeto, aquela biblioteca que você pode estar criando, melhor é que outras pessoas consigam consumir. E para você consumir um módulo também é bem simples. A gente vai trabalhar com outro tipo de bloco que a gente não tinha colocado ainda aqui no Terraform, o outro bloco type. E da mesma forma você vai ter ali o bloco label definindo o nome dele naquele projeto e dentro você vai especificar o source, que bloco é esse, que módulo é esse que eu estou querendo consumir.

**[07:15]** No caso, você pode consumir módulos locais, você pode consumir módulos que estão em um repositório Git, que estão ali também em um Regis, o Terraform Regis, por exemplo, e vai especificar também a versão daquele módulo e variáveis que podem estar ali definidas na documentação daquele módulo. Por isso que é importante também você ter ali o README, porque ali você vai colocar, você tem que setar essa variável, essa variável representa isso aqui, é utilizado com essa finalidade. Então, é importante você ter essa estrutura. Ah, também tem um ponto muito importante. Os meta-argumentos como count, depend-on, for-it, provider, todos eles você pode utilizar também no módulo.

**[08:00]** Então, se você quiser criar dois elementos do mesmo módulo. Então se você quiser criar ali dois elementos do mesmo módulo, você pode usar um count, você pode usar um for it, sem problema nenhum. Eu vou te mostrar agora como é que você vai estruturar isso, como é que você vai criar ali um módulo. Eu vou mostrar aqui localmente utilizando o local file e depois eu vou mostrar um exemplo prático criando ali na DigitalOcean uma solução de infraestrutura utilizando módulos.

---

← [Projeto utilizando funções](../m08-momento-hands-on-03/dp12-m08-a01-projeto-utilizando-funcoes.md) · [Criando um módulo](../m09-terraform-modules/dp12-m09-a02-criando-um-modulo.md) →
