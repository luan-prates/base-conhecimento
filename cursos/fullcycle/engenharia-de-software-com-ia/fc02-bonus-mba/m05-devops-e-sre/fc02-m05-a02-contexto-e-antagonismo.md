---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Bônus MBA"
modulo: "Devops e SRE"
aula: 2
titulo: "Contexto e antagonismo"
duracao: "09:44"
status: transcrita
conteudo_id: 15401
video_id: "3e7b7619-386c-4d6f-a82c-80360f7aef7e"
temas: []
---

# Contexto e antagonismo

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Bônus MBA](../fc02-bonus-mba.md) › [Devops e SRE](fc02-m05-devops-e-sre.md)

← [DevOps e SRE](../m05-devops-e-sre/fc02-m05-a01-devops-e-sre.md) · [Resolução](../m05-devops-e-sre/fc02-m05-a03-resolucao.md) →

## Resumo da plataforma

### Separação histórica entre áreas
A organização tradicional de software costumava dividir o fluxo em etapas e equipes distintas: desenvolvimento, testes, build/release e operação. Essa separação parecia lógica porque cada grupo assumia uma responsabilidade específica do ciclo de entrega. O problema surge quando o sistema passa por várias mãos com objetivos locais diferentes, sem que exista responsabilidade compartilhada pelo comportamento final em produção.

### O papel de QA, build/release e operação
QA validava o software antes da entrega, enquanto build/release cuidava de empacotar e publicar aquilo que já era considerado pronto. Depois disso, a operação assumia a responsabilidade de manter o sistema funcionando e monitorado em produção. Essa cadeia cria uma transferência sucessiva de responsabilidade: cada área entrega para a próxima, mas ninguém controla sozinha o efeito completo da mudança no ambiente real.

### Por que desenvolvimento gera risco operacional
Retomando o cenário do sistema que precisa mudar sem cair, o desenvolvimento enxerga valor na alteração contínua do software. Cada nova feature, correção ou ajuste de comportamento introduz variabilidade, e variabilidade significa possibilidade de bug, regressão ou efeito colateral. Por isso, mesmo quando a mudança é necessária para o negócio, ela também aumenta o risco percebido por quem sustenta o sistema em produção.

### Por que operação resiste à mudança
Operação é cobrada pela continuidade do serviço, então sua lógica natural é reduzir fontes de instabilidade. Quanto menos mudanças entram, menor tende a ser a chance de incidentes, falhas de deploy ou degradação inesperada. A resistência à mudança não nasce de má vontade; ela é consequência direta de um objetivo legítimo: preservar estabilidade operacional.

### Antagonismo organizacional como efeito dos silos
Quando desenvolvimento e operação são estruturados como grupos separados, seus objetivos válidos passam a colidir no dia a dia. Um lado é pressionado a mudar mais rápido para atender a empresa; o outro é pressionado a impedir que essas mudanças derrubem o serviço. O antagonismo não é um defeito moral das pessoas, mas um efeito previsível de uma estrutura em silos que distribui metas incompatíveis sem mecanismos adequados de alinhamento.

### A pergunta de culpa como agravante
O conflito piora quando ocorre um problema e a organização reage com a pergunta “de quem é a culpa?”. Nesse ponto, cada área tende a se defender com base no seu trecho do processo: o desenvolvimento diz que funcionava localmente e passou por QA; a infraestrutura responde que apenas fez o deploy do que recebeu. A investigação deixa de priorizar recuperação e aprendizado e passa a reforçar fronteiras entre equipes.

### Consequência prática do modelo tradicional
Esse arranjo produz atrito exatamente no momento em que a cooperação deveria ser máxima: durante falhas, releases problemáticos e comportamentos inesperados em produção. Em vez de convergir para restaurar o serviço rapidamente, as áreas podem entrar em disputa sobre origem do erro e responsabilidade. É esse tipo de antagonismo estrutural que justifica a necessidade de abordagens como DevOps e, depois, SRE, já referenciadas anteriormente.

## Transcrição

**[00:00]** Bom pessoal, seguinte, indo direto aqui pra tela do meu computador O que eu acredito claramente, tá? É que existe muita confusão sobre a parte de DevOps e SRE Inclusive muita gente não sabe nem direito a diferença entre DevOps e SRE Inclusive eu já vi isso acontecer até mesmo com pessoas que trabalham nessa área de DevOps e SRE. Inclusive, eu já vi isso acontecer até mesmo com pessoas que trabalham nessa área de DevOps e SRE, acabam colocando tudo no mesmo saco, mas as coisas são um pouco diferentes. E para isso, eu preciso explicar rapidamente alguns conceitos e algumas ideias para fazer um pouco de sentido, pra fazer um pouco de sentido, inclusive pra você que talvez ache que DevOps SRE tá muito mais ligado à infraestrutura, a servidores, a trabalhar com cloud e etc, e não necessariamente programar, tá?

**[01:06]** Então eu quero desmistificar isso aqui pra você. Beleza? Então vamos nessa, galera. Primeira coisa que a gente tem que entender que quando a gente começou a trabalhar com software de forma geral, né? Como é que normalmente funcionava alguns processos, tá? Esses processos, eles eram às vezes muito claros. O que que isso significava? A gente tinha o dev, legal, isso que eu estou pulando partes de especificação de sistema e tudo mais. Aí o que acontecia? O desenvolvedor, ele fazia o software e nesse momento que ele fazia o software, ele precisava de algumas peças. E na realidade, quais eram essas peças aqui?

**[01:52]** A parte 1, normalmente de testes, a parte aqui de build and deploy. Eu estou simplificando esse fluxo, tá? Eu estou simplificando um pouco esse, tá? Eu estou simplificando um pouco esse fluxo. Então, o que acontece? Aqui, ele realmente fazia o desenvolvimento do software e entregava esse software, certo? No momento que ele fazia a entrega desse software, esse software, ele tinha que ir para equipes, né? Ou áreas específicas aqui de testes, né? Ou áreas específicas aqui de testes, né? QA e etc. Após isso, o que que acontecia? Né? A gente tinha uma outra equipe que normalmente chamavam de build and release.

**[02:44]** Tá? Que no final das contas fazia o que? pegava com que esse software que em tese está funcionando e fazia o deploy, tá? então se você começa a perceber aqui nesse momento, a gente acaba tendo áreas diferentes na empresa. Quais são essas áreas diferentes? Aqui eu tenho o desenvolvedor, que é muito claro. Aqui eu tenho a área de QA, que hoje ainda existe. E aqui, normalmente, a gente tem a área de operação. Legal? E nessa área de operação, a gente tinha ainda uma outra, entre aspas, sub-área.

**[03:32]** Certo? Que é o quê? Manter todo esse sistema estável, tá? Eu vou chamar isso aqui de manter e monitorar. estável, tá? Eu vou chamar isso aqui de manter e monitorar. Porque a partir daqui, o software, ele já tinha... manter funcionando, manter... Eu vou colocar apenas monitorar pra não partir do princípio que manter é fazer o desenvolvimento, tá? Então, basicamente, era um pouco dessa forma que as coisas aconteciam, né? E eu estou simplificando bastante para você. Então, essa parte aqui ficava sobre operação. Qual que é o grande problema aqui nesse caso, pessoal?

**[04:19]** O grande problema é que, no final do dia, a gente tinha alguns perrengues. E quais eram esses perrengues? O desenvolvedor acaba fazendo algo um pouco diferente desse cara aqui. Então, novamente, eu tenho o desenvolvedor. E esse cara aqui, nesse momento, eu vou pintar ele de azul. Então, eu vou pintar esse cara de azul. E eu tenho esse cara de operação, que eu vou pintar ele de vermelho. Você vai entender por que eu estou pintando esse cara de formas diferentes. O que acontece? Esses caras, principalmente nessa época, eles eram quase que antagonistas. A gente caiu num mundo onde a gente tinha dois clubinhos.

**[05:08]** A gente tinha o clubinho do desenvolvedor versus o clubinho da pessoa que fazia a parte de operação ali da aplicação. E isso, de forma geral, tinha algumas consequências. Essa consequência, ela tinha um problema. Por que esses caras acabavam se vendo como antagonistas? Eles começavam a se ver como antagonistas principalmente porque o que o desenvolvedor faz em um sistema? O desenvolvedor em um sistema, ele gera instabilidade. O que significa instabilidade?

**[05:57]** Instabilidade. O que é gerar instabilidade? A todo tempo, ele precisa fazer mudanças no software. E essa mudança no software gera bugs ou comportamentos diferentes. Legal? Agora, o que acontece? O nosso amigo de operação tem um outro objetivo. Ou seja, é como se tivessem conflitos de interesse. Ele quer estabilidade no sistema. Então, para esse cara fazer o papel dele, quanto menos mexe, é melhor.

**[06:45]** Quanto menos mudança, melhor. Então, basicamente, o que a gente tem aqui é, são caras rivais. Enquanto um quer colocar coisa nova para atender a empresa, o outro quer que o sistema fique funcionando cada vez melhor. E quanto mais mudança que aconteça, pior, pode ser maior é o risco de as coisas darem errado e cair o problema no colo desse cara da operação. Qual que é o grande problema? Esses caras, eles começavam, dependendo do sistema, a ter esses conflitos em alguns momentos do tipo. De quem é a culpa?

**[07:34]** Como assim de quem é a culpa, galera? O lance é o seguinte. Deu problema. De quem é a culpa? O que vai acontecer muitas vezes? O desenvolvedor falou o seguinte, na minha máquina funciona e passou por QA. Legal? Então, na minha máquina funciona e passou para a área de teste. Legal? O cara de infraestrutura, o que ele vai falar?

**[08:21]** infraestrutura, o que ele vai falar? Antes estava funcionando, eu não fiz nada além do deploy. E aí, a gente começava a ter um problema exatamente complexo aqui principalmente que esse momento de quem é a culpa é o momento mais crítico tá porque uma coisa é a gente não concordar com algo enquanto a pele de ninguém tá em risco o maior problema é quando a gente começa concordar com algo enquanto a pele de ninguém tá em risco. O maior problema é quando a gente começa a brigar entre essas, eu tô dramatizando um pouco, tá, galera? Mas o problema é quando a gente começa a dramatizar, dramatizar não, a brigar em momentos onde o objetivo tem que ser comum, fazer as coisas funcionarem mais rápidas possíveis, tá?

**[09:26]** No próximo vídeo eu vou continuar essa história e vou mostrar como que essa galera, eles acabavam fazendo isso, as consequências disso, e daí em seguida eu vou falar pra vocês como que o mundo hoje, ele tá funcionando, tá? Então, vamos nessa!

---

← [DevOps e SRE](../m05-devops-e-sre/fc02-m05-a01-devops-e-sre.md) · [Resolução](../m05-devops-e-sre/fc02-m05-a03-resolucao.md) →
