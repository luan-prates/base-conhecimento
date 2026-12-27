---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Design Docs com IA"
modulo: "Introdução"
aula: 5
titulo: "Problemas conhecidos"
duracao: "05:24"
status: transcrita
conteudo_id: 16963
video_id: "b990ad1d-27ee-4371-b8ba-a6f2aabe9084"
temas: []
---

# Problemas conhecidos

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Design Docs com IA](../fc07-design-docs-com-ia.md) › [Introdução](fc07-m02-introducao.md)

← [Agile](../m02-introducao/fc07-m02-a04-agile.md) · [Documentação na era da IA](../m03-documentacao-na-era-da-ia/fc07-m03-a01-documentacao-na-era-da-ia.md) →

## Resumo da plataforma

### Documentação ausente versus desatualizada
A ausência de documentação já cria dependência de memória informal, mas a documentação desatualizada pode ser ainda mais perigosa porque transmite confiança falsa. Quando números, regras ou guidelines estão errados, o time toma decisões com base em um retrato incorreto do sistema. O problema deixa de ser apenas falta de contexto e passa a ser contexto enganoso. Nesse cenário, o documento não reduz risco: ele introduz risco operacional.

### Dados errados levam a decisões erradas
Um documento técnico influencia implementação, priorização e manutenção; por isso, erro documental não é neutro. Se o time acredita em métricas, fluxos ou restrições que já não correspondem ao software real, as decisões seguintes herdam esse erro. A analogia do velocímetro resume bem o efeito: agir com base em uma leitura incorreta produz uma resposta incorreta, mesmo quando a execução parece racional. Documentação confiável precisa ser tratada como fonte de decisão, não como arquivo histórico decorativo.

### Priorização da entrega sobre a documentação
A pressão por deploy, sprint e entrega imediata empurra a documentação para depois, mesmo quando o time reconhece seu valor. Isso não contradiz a ideia já vista de que documentação não deve ser um fim em si mesma; o problema surge quando “depois” vira “nunca”. O resultado é um fluxo em que o software evolui, mas o contexto das decisões não acompanha essa evolução. A dívida não é apenas técnica: é também informacional.

### Fatores culturais e operacionais
A dificuldade de documentar não nasce só de escolha individual; ela também reflete cultura organizacional e pressão operacional. Times sob urgência constante tendem a tratar registro de contexto como atividade secundária, porque o benefício aparece no médio prazo, enquanto a cobrança da entrega é imediata. Isso enfraquece o valor percebido da documentação no dia a dia. Quando a organização mede apenas velocidade de entrega, o comportamento natural é sacrificar manutenção do conhecimento.

### Compliance em contextos regulados
Em ambientes regulados, como bancos e setores com forte atuação de compliance, a documentação mínima deixa de ser opcional. Ela existe para garantir rastreabilidade, padronização e capacidade de auditoria, mesmo quando o time está sob pressão. Isso muda o custo de não documentar: além de desorganização técnica, surge risco regulatório. Nesses contextos, documentar faz parte da operação formal do produto.

### Custo de produção e manutenção
Escrever documentação de qualidade costuma ser lento, cansativo e cognitivamente caro, especialmente quando o autor precisa estruturar contexto para onboarding, continuidade e alinhamento técnico. O esforço não termina na primeira versão: assim que o software muda, o documento começa a envelhecer. Retomando o cenário do projeto com documentação, o problema não é apenas escrever um bom texto, mas sustentar sua utilidade ao longo do tempo. Sem manutenção recorrente, o investimento inicial perde valor rapidamente.

### Documentação pouco lida pelo time
Documentação que quase ninguém lê gera baixo retorno percebido, mesmo quando exigiu alto esforço para ser produzida. Em projetos corridos, a urgência por corrigir bugs, implementar features e fazer deploy empurra a leitura para o fim da fila. Isso cria um ciclo ruim: o time lê pouco porque a pressão é alta, e passa a valorizar menos a documentação porque quase não a usa. Quando isso acontece, o problema não é só produzir conteúdo, mas inseri-lo no fluxo real de trabalho.

### Desconhecimento sobre tipos de documento
Nem todo problema de documentação é falta de disciplina; muitas vezes o time simplesmente não sabe qual documento criar para cada necessidade. Retomando a escolha do documento adequado ao contexto, já estabelecida antes, o ponto novo aqui é a consequência prática do desconhecimento: usar um template genérico para tudo produz documentos confusos, longos e pouco úteis. Cada tipo documental atende uma função específica, e errar essa escolha compromete leitura, manutenção e decisão. Documentar bem depende tanto de escrever quanto de selecionar o artefato correto.

### Valor percebido e integração ao fluxo real
Quando a documentação é vista como tarefa paralela, ela compete com desenvolvimento e tende a ser adiada. O valor percebido aumenta quando o time entende que registrar decisões, restrições e contexto reduz retrabalho, acelera onboarding e melhora continuidade operacional. Isso exige integrar documentação ao fluxo real de desenvolvimento, e não tratá-la como atividade eventual. Sem essa integração, o documento envelhece, perde credibilidade e deixa de orientar o trabalho.

### Inteligência artificial como próximo contexto
Esses problemas explicam por que a discussão não termina em “documentar mais” ou “documentar menos”. O desafio real é produzir documentação confiável, proporcional, lida e sustentável dentro da rotina de engenharia. Esse diagnóstico prepara a transição para o próximo contexto: usar inteligência artificial para reduzir atrito de produção, manutenção e consumo documental. A questão central passa a ser como tornar a documentação útil o suficiente para pessoas e também para sistemas apoiados por IA.

## Transcrição

**[00:01]** E pessoal, seguinte, a gente falou rapidamente sobre a Jail, e agora eu quero que a gente volte, de forma geral, a pensar especificamente sobre documentação, tá? Porque a gente viu da onde nós estávamos, lá daquele modelo waterfall, até a gente chegar no momento que a gente está hoje, que a gente está começando a mudar muita coisa por conta da inteligência artificial, Mas documentação é algo que existe até hoje. Empresas que trabalham de uma forma extremamente séria, elas têm documentação. Mas a gente tem alguns problemas extremamente conhecidos e comuns para que a gente trabalhe com documentação. E eu acredito que, se você está no mercado já há algum tempo, eu acho que esses pontos que eu estou trazendo aqui é quase que chover no molhado, mas vale a pena a gente lembrar.

**[00:54]** Ou seja, muitas vezes a gente pega um documento, um projeto que a documentação praticamente não existe. E, honestamente, tem hora que eu não sei o que é pior, uma documentação que não existe ou uma documentação fortemente desatualizada. Porque quando você tem números errados, quando você tem guidelines errados, faz com que normalmente você comece a... tomar decisões erradas, a mesma coisa como olhar o velocímetro de um carro e você achar que está andando a 100 por hora e na realidade você está a 140. Então, dados errados fazem com que a gente tome decisões erradas. Outra coisa é que um outro problema grave que a gente tem é que a gente tem uma priorização na criação do software ao invés de documentar. Eu não estou dizendo que o mais importante é o software, a documentação não deve ser um fim em si mesma, mas como a gente sempre vive naquela pressão, vamos fazer deploy, tem que entregar aquela sprint e daqui a pouco a gente documenta assim que for para o ar, a gente acaba deixando muitas vezes de documentar, tá? Por quê? Porque Além de ser cultural, existe muitas pressões que a empresa sofre, então vai depender muito de como que funciona a empresa, né? Normalmente, por exemplo, grandes bancos, áreas que têm muitos departamentos de compliance e coisas desse tipo, você forçadamente precisa ter o mínimo de documentação dentro de um determinado padrão e tudo mais, tá? Um outro ponto, um ponto aí interessante também é que

**[02:36]** Se você já criou alguma documentação alguma vez, provavelmente você já deve saber que é um processo extremamente chato, é um processo extremamente lento. Eu não sei o que você acha disso, mas eu não gosto de abrir um arquivo novo e começar a escrever um documento. Às vezes, eu gastava três, quatro dias para criar um documento realmente decente para que o software ficasse realmente bem documentado para novos funcionários, para facilitar o onboarding e coisas desse tipo, mas era chato, era amassante, e depois, três semanas, cinco semanas depois, a gente via essa documentação desatualizada, e aí você tem um filho que você criou, você criou essa documentação, você tem que manter esse cara atualizado sempre, tá?

**[03:23]** Uma outra coisa também, e isso aí dá vontade de chorar, é que raramente a documentação é lida por todo o time, tá? Ou seja, a documentação acaba agregando pouco valor, tá? Eu não sei se na empresa que você trabalha você realmente já leu todas as documentações do projeto que você está trabalhando. Eu conheço muita gente que não leu, eu já entrei em projetos que estavam extremamente corridos, tinha que fazer o deploy para ontem, já passaram uma feature, alguns bugs que eu tinha que corrigir, e a última coisa que eu fui fazer foi ler documentação, tá? E um ponto importante também é que muitos desenvolvedores, líderes de diversas áreas, tem área de produto também, eles não sabem criar um documento certo para cada caso de uso.

**[04:14]** Então, isso aí também é algo que faz com que a gente tenha um problema muito grande de gerar documentação, porque a gente não sabe documentar, porque existem diversos tipos de documento. Cada tipo de documento tem uma função, cada tipo de documento tem um objetivo, e se você quiser criar um documento um template, vamos dizer assim, que sirva para qualquer coisa, simplesmente você vai ficar muito perdido. E aprender a fazer uma documentação provavelmente não é algo que você quer comprar um curso só para aprender a documentar. Ou se na sua empresa você vai ter um treinamento apenas de como documentar. Algumas Big Decks tem, passam por muitos desses processos.

**[05:02]** Mas, o grande ponto é que a gente conhece muito pouco sobre tipos de documento, o que documentar, o que não documentar, o que é importante e o que não é importante. Beleza? Então, esse aí é um ponto que é extremamente relevante. Próximo vídeo, a gente vai começar a contextualizar agora com o mundo da inteligência artificial. Vamos nessa!

---

← [Agile](../m02-introducao/fc07-m02-a04-agile.md) · [Documentação na era da IA](../m03-documentacao-na-era-da-ia/fc07-m03-a01-documentacao-na-era-da-ia.md) →
