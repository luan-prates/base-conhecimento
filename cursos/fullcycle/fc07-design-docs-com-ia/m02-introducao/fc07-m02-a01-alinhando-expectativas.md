---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Design Docs com IA"
modulo: "Introdução"
aula: 1
titulo: "Alinhando expectativas"
duracao: "03:38"
status: transcrita
conteudo_id: 16959
video_id: "ff6424f7-a763-4280-a883-01d42914dc52"
temas: []
---

# Alinhando expectativas

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Design Docs com IA](../fc07-design-docs-com-ia.md) › [Introdução](fc07-m02-introducao.md)

← [Plugins Claude Code](../m01-material/fc07-m01-a05-plugins-claude-code.md) · [Contextualizando o mundo da documentação](../m02-introducao/fc07-m02-a02-contextualizando-o-mundo-da-documentacao.md) →

## Resumo da plataforma

### Documentação como ativo de engenharia
Documentação útil é um ativo de engenharia porque preserva contexto operacional que, sem registro, fica espalhado em memória, conversas e mensagens. Em um projeto sem esse ativo, decisões se perdem, o time se desalinha e cada nova discussão reabre dúvidas já resolvidas. Quando o contexto é registrado de forma consultável, ele deixa de depender de pessoas específicas e passa a sustentar continuidade técnica. O valor não está em “ter documentos”, mas em transformar conhecimento volátil em insumo reutilizável.

### Por que documentação burocrática fracassa
Documentação fracassa quando é produzida como obrigação formal, sem ligação com decisões reais do desenvolvimento. Nesse cenário, o documento envelhece rápido, deixa de refletir o sistema e passa a ser ignorado por quem implementa, revisa ou mantém o software. O problema central não é escrever, mas escrever algo que não serve ao fluxo de trabalho. Documento sem propósito vira custo; documento orientado por uso vira ferramenta.

### O efeito da IA sobre o valor da documentação
A IA aumenta o retorno de uma documentação bem escrita porque consegue consumir esse conteúdo como contexto de trabalho. Se o projeto registra decisões, restrições e objetivos desde o início, um modelo pode usar esse material na janela de contexto para responder com mais precisão, gerar artefatos mais alinhados e reduzir interpretações erradas. Isso muda a natureza do documento: ele não serve apenas para pessoas lerem depois, mas também para sistemas apoiarem execução no presente. Quanto melhor o contexto documentado, maior a assertividade do apoio automatizado.

### Documentação como insumo para modelos de IA
Modelos de IA não inferem corretamente o contexto específico do projeto quando esse contexto só existe em conversas soltas ou na memória do time. Eles funcionam melhor quando recebem insumos explícitos: objetivos, decisões, escopo, critérios e linguagem do domínio. Por isso, documentar cedo cria uma base que pode ser reutilizada ao longo de todo o ciclo do software, do primeiro dia até fases maduras de operação. O documento passa a ser parte do sistema de produção de conhecimento do time.

### Escolha do documento adequado ao contexto
Nem todo problema de comunicação pede o mesmo tipo de documento, e parte da maturidade técnica está em saber qual artefato usar em cada situação. Design Docs são um tipo importante dentro de um conjunto maior de documentos, mas não substituem toda a documentação do projeto. A escolha correta depende do objetivo: registrar decisão, alinhar implementação, comunicar contexto ou sustentar colaboração com IA. Sem essa distinção, o time tende a usar documentos errados para problemas diferentes.

### Adoção prática desde o início do projeto
O ganho da documentação aparece mais cedo quando ela entra no projeto desde os primeiros dias, e não apenas quando o sistema já está complexo. Registrar contexto no dia 1, no dia 2 e no dia 3 evita que decisões iniciais virem conhecimento implícito difícil de recuperar depois. Isso reduz retrabalho e melhora o alinhamento entre desenvolvimento, comunicação interna e evolução técnica. Documentar cedo não é excesso de processo; é prevenção de perda de contexto.

### Documentação viva e workflows apoiados por IA
Documentação viva é aquela que continua acompanhando o estado real do projeto em vez de congelar após a primeira versão. Para isso, o time precisa de workflows claros de atualização, revisão e reaproveitamento, inclusive com apoio de IA para manter consistência e reduzir esforço operacional. O objetivo não é acumular texto, mas manter um conjunto confiável de referências úteis no dia a dia. Quando a documentação permanece atualizada, ela melhora tanto a colaboração humana quanto a qualidade da assistência automatizada.

### Relação entre documentação e fluxo de desenvolvimento
Documentação muda o fluxo de desenvolvimento porque altera como decisões são comunicadas, recuperadas e executadas dentro da empresa. Um time que registra contexto de forma útil reduz dependência de alinhamentos repetitivos e consegue avançar com menos ambiguidade. Isso afeta diretamente colaboração, velocidade e qualidade das entregas. O impacto prático aparece quando o documento deixa de ser um anexo burocrático e passa a participar do trabalho cotidiano.

## Transcrição

**[00:01]** Olá, pessoal, tudo bem? A gente está iniciando agora uma nova disciplina, onde a gente vai falar especificamente muito sobre design docs, documentação, e como que essas documentações realmente podem contribuir para o nosso projeto, para a comunicação entre os nossos pares, o nosso time, com a empresa, mas também como que essas documentações consigam ser um ativo para o seu projeto quando nós estamos utilizando inteligência artificial. Eu acredito que, ao longo do tempo, a documentação acabou ganhando uma conotação extremamente burocrática, que fica desatualizado algo, vamos dizer assim, rapidamente, e que, na prática, muitos desenvolvedores, muitas pessoas que acabam trabalhando com determinado projeto, acabam nem lendo tais documentações, tá? Por outro lado, agora, na era da inteligência artificial, as documentações são pontos extremamente importantes. As documentações, hoje em dia, elas vão te ajudar a ter um ativo extremamente forte do dia 1 que você criou ela ou do dia 365 que você vai estar rodando aquele software e um projeto utilizando inteligência artificial vai poder ler essa documentação, colocar na janela de contexto, entender o que está fazendo e conseguir ser muito mais assertivo. Eu acho que o grande ponto principal quando a gente está falando em documentação, e agora especificamente onde a gente vai falar sobre design docs, é que muitas vezes a gente não conhece a gama de tipos de documentos que a gente tem na nossa área técnica e quando a gente deve utilizar esses tipos de documentos. Então, para que a gente consiga alinhar as nossas expectativas nessa disciplina,

**[01:54]** O nosso ponto principal aqui é que vocês têm uma fundamentação bem clara sobre documentações comuns, tá? Design Docs especificamente, tá? E também quando você deve utilizar cada coisa. Um outro ponto importante é que eu tenho absoluta certeza que fazer documentação, gerar documentação não é a coisa mais prazerosa desse mundo, mas eu prometo fortemente para você que eu vou dar o meu melhor aqui para que a gente consiga tornar essas aulas, esses vídeos um pouco dinâmicos para que vocês consigam testar e sair utilizando diversos design docs no dia 1, no dia 2, no dia 3 do projeto que você está desenvolvendo. Você vai perceber que isso vai mudar completamente o seu fluxo de desenvolvimento, a forma de como você se comunica dentro da empresa e também lembrar que a gente pode ter workflows bem claros trabalhando com o IA para que a gente consiga manter essa documentação realmente viva, atualizada, porque isso vai fazer muita diferença.

**[02:57]** Maravilha? Então, saiba que eu vou dar o nosso melhor aqui para que a gente consiga fazer com que essa disciplina de Design Docs não seja apenas uma disciplina do tipo, eu vou ter que escrever uma documentação. Mas eu quero ajudar você a ressignificar esse nível de importância e como que isso vai mudar o jogo para você na hora que você vai desenvolver um software daqui para frente. Beleza? Então, vamos nessa, porque tem bastante coisa para a gente ver, apesar de que essa disciplina está de longe de não ser uma das maiores disciplinas que a gente tem no nosso curso. Beleza? Mas ela é completamente indispensável. Vamos nessa, pessoal.

---

← [Plugins Claude Code](../m01-material/fc07-m01-a05-plugins-claude-code.md) · [Contextualizando o mundo da documentação](../m02-introducao/fc07-m02-a02-contextualizando-o-mundo-da-documentacao.md) →
