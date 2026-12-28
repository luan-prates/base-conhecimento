---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Introdução"
aula: 3
titulo: "Microsserviços vs Monolíticos"
duracao: "10:58"
status: transcrita
conteudo_id: 9017
video_id: "4701c4ac-0282-41eb-84ea-f0c5e87fb881"
temas: []
---

# Microsserviços vs Monolíticos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Introdução](f324-m01-introducao.md)

← [Conceitos básicos](../m01-introducao/f324-m01-a02-conceitos-basicos.md) · [Quando utilizar microsserviços](../m01-introducao/f324-m01-a04-quando-utilizar-microsservicos.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora que a gente entendeu esses conceitos, esses pilares básicos sobre microserviços, a gente vai falar um pouquinho sobre quais são as diferenças principais entre microserviços e sistemas monolíticos. Isso acontece bastante para a gente entender. Vamos lá. Primeira coisa que a gente tem que colocar, deixa eu aumentar isso aqui, quais as principais diferenças entre sistemas monolíticos e microserviços. Quais são essas principais diferenças?

**[00:45]** Muita gente acaba perguntando, será que eu estou realmente desenvolvendo microserviços ou será que eu estou trabalhando com sistemas monolíticos. A primeira coisa que a gente tem que entender aqui, o nosso ponto, vamos colocar aqui, microserviços versus monolíticos. Primeira coisa que a gente tem que se ligar quando a gente vai falar sobre isso é o seguinte, uma das diferenças são os objetivos barra o domínio bem definido, ou seja, quando a gente está falando em sistemas monolíticos, normalmente a gente tende a resolver tudo num único sistema.

**[01:41]** Essa é uma diferença muito grande. No lado dos microserviços, a gente tende a fazer objetivos definidos. Nos monolíticos, a gente tem, no final das contas, toda a aplicação, todos os contextos dentro do mesmo sistema. Esse aqui é um ponto importante, deixa eu até aumentar aqui para ficar um pouco mais claro para você conseguir ver.

**[02:33]** Agora, o que mais a gente tem em relação a objetivos e etc? Normalmente a gente tem linguagens de programação. Normalmente quando a gente está falando de microserviços, a gente pode ter, no final das contas, diversas tecnologias, já quando a gente está trabalhando com sistemas monolíticos, normalmente a gente tem uma única tecnologia. Obviamente, galera, a gente tem algumas exceções aí, eu estou trabalhando com Kotlin, depois tem um pouco de código Java, essas coisas desse tipo, mas de forma geral, você não vai poder, por exemplo, dentro de um sistema monolítico, que está sendo feito em C-sharp, desenvolver um módulo em PHP e depois o outro módulo, por exemplo, em Kotlin, porque você vai ver normalmente as mesmas tecnologias.

**[03:44]** Isso tem vantagem? Tem, porque a gente sabe que o time todo, se ele dominar uma única tecnologia, tudo vai ficar um pouco mais fácil para ele, é mais fácil de contratar normalmente também. Por outro lado, o que acontece? Às vezes você tem desafios técnicos que eventualmente naquela tecnologia fica um pouco melhor, então você pode variar de tecnologia. Poxa, eu preciso de um negócio com altíssima escalabilidade e performance, eu vou trabalhar com Go, nisso aqui eu vou ter um monte de crude, não sei o que, eu vou fazer um sistema em Java, nisso aqui eu preciso ter um monte de... trabalhar com isso, vou fazer em .NET.

**[04:29]** Então esses tipos de coisa com micro serviços nos ajudam, mas a gente vai ver mais para frente que também em relação ao lado de governança pode virar uma bagunça, então a gente tem que tomar muito cuidado em relação a isso. Outro ponto importante em diferenças entre micro serviços e sistemas monolíticos, processo de deploy, o que acontece? Quando a gente está falando em micro serviços e a gente está falando em uma arquitetura com diversos micro serviços, o deploy dele é mais, como eu posso dizer, a gente tem menos risco, porque quando a gente cai um micro serviço, a gente não está caindo todos os sistemas.

**[05:24]** Já no caso do deploy de um sistema monolítico, quando a gente vai fazer esse deploy, a gente pode ter um risco maior, a gente tem um risco maior de tudo cair. Obviamente se você ter políticas de CI, de trabalhar com CI, de ambiente de staging, trabalhar com testes automatizados, a gente vai minimizar muito esse risco, mas tem, faz parte, está tudo ali dentro de um mesmo pacote. Galera, se você perceber, eu queria que você entendesse uma coisa, tudo isso que eu estou falando não significa que o micro serviço é vantagem e o monolítico é desvantagem.

**[06:14]** Às vezes, como eu disse, trabalhar com uma única tecnologia pode ser uma grande vantagem, uma única aplicação que tem tudo também, às vezes, pode ser uma grande vantagem, você não precisa ficar perdido em um monte de deploy, em um monte de esteiras de CI, CD e etc. Você pode ter um risco maior, mas você tem apenas uma aplicação para fazer deploy. Com micro serviços, você tem milhares de esteiras de CI, CD, de processos de teste e coisas desse tipo. Então percebam que o que eu estou falando aqui não significa que um é vantagem e outro é desvantagem. Só estou dizendo como que a coisa ali acaba funcionando. E da mesma forma, quando a gente tem esse processo todo, a gente consegue separar melhor o pessoal, ou seja, nível organizacional das equipes.

**[07:22]** Por quê? Porque eu consigo colocar nos micro serviços, eu posso colocar uma equipe por micro serviço, alguma coisa desse tipo, ou algumas equipes com alguns micro serviços. No caso de sistemas monolíticos, o que acontece? Eu tenho todas as equipes trabalhando no mesmo sistema. Todas as equipes no mesmo sistema. Tem problema todas as equipes trabalharem no mesmo sistema? Depende. Depende novamente, como eu disse para você. Não significa que um é vantagem e outro é desvantagem.

**[08:10]** Se o sistema monolítico foi um sistema bem feito, você pode trabalhar com módulos, cada módulo pode ter uma equipe. Então depende muito como você organizou. Agora, com certeza, se for um sistema monolítico que tudo tem dependência e as coisas estiverem todas bagunçadas, realmente você vai ter um problema muito grande com conflitos, com gente mexendo em diversos arquivos, etc. Então tudo depende de como você vai trabalhar. Da mesma forma como micro serviços. Não adianta também você separar equipes e quando você vai ver, as equipes vão cuidar cada uma de 50 micro serviços. Aí ferrou também. Não adianta, porque a equipe vai ficar perdida também no meio de todo esse processo.

**[08:59]** Então novamente, nem tudo isso é vantagem ou desvantagem ou coisas desse tipo. Quais outras diferenças que a gente pode ter entre sistemas monolíticos e micro serviços aqui? Uma coisa que você vai perceber, conforme o tempo vai passar, é que nem sempre você vai precisar começar sua aplicação com micro serviços. Então os sistemas monolíticos, por padrão, eles vão te ajudar muito a começar um projeto ou uma POC, uma Proof of Concept.

**[09:50]** Então no caso do sistema monolítico, é o mais simples, está tudo ali no mesmo sistema. Então raramente a gente vai acabar tocando sobre esse assunto, que é muito complexo você começar um sistema onde você não entende 100% do domínio dos contextos e já sair trabalhando com micro serviços. Então a gente tem esses pontos. Galera, obviamente, quando a gente está trabalhando em relação sobre micro serviços e sistemas monolíticos, a gente tem diversos pontos ali que a gente tem que se ligar. Mas é importante você entender toda essa visão de como essas coisas funcionam.

**[10:38]** Outra coisa importante, a gente está falando aqui dos micro serviços de forma mais pontual. Daqui a pouco a gente vai falar sobre a arquitetura baseada em micro serviços. E daí a gente vai ter uma visão um pouco mais ampla sobre tudo isso que a gente está falando. Maravilha? Então é isso aí.

---

← [Conceitos básicos](../m01-introducao/f324-m01-a02-conceitos-basicos.md) · [Quando utilizar microsserviços](../m01-introducao/f324-m01-a04-quando-utilizar-microsservicos.md) →
