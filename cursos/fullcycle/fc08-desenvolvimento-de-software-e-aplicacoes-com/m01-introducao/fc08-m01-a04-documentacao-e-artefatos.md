---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Introdução"
aula: 4
titulo: "Documentação e artefatos"
duracao: "06:21"
status: transcrita
conteudo_id: 17380
video_id: "a6f30128-f8bd-475e-9f96-2fc0a3882eee"
temas: []
---

# Documentação e artefatos

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Introdução](fc08-m01-introducao.md)

← [Paralelização](../m01-introducao/fc08-m01-a03-paralelizacao.md) · [Arquitetura de Software e solução](../m01-introducao/fc08-m01-a05-arquitetura-de-software-e-solucao.md) →

## Resumo da plataforma

### Documentação como centro do processo
Documentação deixa de ser um artefato secundário e passa a ser a principal fonte de verdade do desenvolvimento com IA. Quando a execução é delegada a agentes e workflows já conhecidos, o resultado depende menos da digitação manual do código e mais da clareza do que foi especificado. Por isso, grande parte do trabalho técnico migra para produzir, revisar e corrigir markdowns, tarefas e especificações. Se a entrada estiver errada, a IA vai escalar esse erro com velocidade.

### Artefatos e especificações
Artefatos são os documentos intermediários que orientam a execução: tarefas, especificações, registros de decisão e outros arquivos que definem o que deve ser construído. Eles importam porque a IA não “adivinha” intenção de produto; ela opera sobre instruções explícitas, contexto disponível e restrições fornecidas. Uma especificação boa reduz ambiguidade, melhora a autonomia da IA e aumenta a chance de o código gerado já nascer alinhado ao objetivo real. Uma especificação ruim produz implementação coerente com o texto, mas incoerente com o produto.

### O efeito cascata do “next” sem revisão
Dar “next” sem revisar os artefatos intermediários cria um efeito cascata: pequenos erros nas tarefas viram desvios maiores nas próximas etapas e terminam em um sistema organizado, porém errado. O problema não é só uma tarefa mal escrita, mas a propagação automática dessa tarefa para novas especificações, novas execuções e novas decisões derivadas. Retomando o cenário de workflow já estabelecido, o risco aparece quando a conveniência de avançar substitui a validação criteriosa do que foi gerado. No fim, pode existir muito output, muita estrutura e pouco produto funcionando.

### Revisão de artefatos é mais crítica que revisão de código
Revisar código continua importante, mas a revisão mais valiosa acontece antes da implementação, nos documentos que instruem a IA. Quando tarefas e critérios estão claros, a qualidade do código tende a subir porque a geração passa a operar com direção correta; além disso, agentes especializados podem refinar, revisar ou simplificar o código depois. O ponto crítico, portanto, não é apenas detectar defeitos no resultado final, mas impedir que a especificação errada contamine toda a cadeia de execução. Corrigir cedo custa menos e evita retrabalho em escala.

### Qualidade do resultado da IA
A qualidade do resultado da IA depende diretamente da qualidade do contexto, das regras e das instruções fornecidas. Isso inclui guidelines, restrições arquiteturais, definição de escopo e critérios de aceitação suficientemente claros para orientar a geração. Mesmo quando o código produzido é tecnicamente bom, ele ainda pode ser inadequado se estiver respondendo a uma especificação ruim. Qualidade, nesse contexto, é aderência ao produto e ao domínio, não apenas limpeza sintática ou estilo de implementação.

### Documentação para controle da IA
Uma categoria de documentação existe principalmente para controlar a própria execução da IA. Entram aqui documentos de progresso, listas de tarefas, estados de revisão, registros de checkpoint e referências que permitem ao agente saber o que já fez, o que falta fazer e quais documentos governam a próxima ação. Esse tipo de artefato funciona como memória operacional e mecanismo de coordenação. Sem ele, a automação perde consistência e volta a depender de supervisão manual excessiva.

### Documentação para consumo humano
Outra categoria é a documentação voltada ao entendimento humano: explicações de produto, regras de negócio, contexto organizacional e decisões que precisam ser lidas por desenvolvedores, arquitetos, gestores e outras pessoas envolvidas. Ela existe porque software não serve apenas para ser executado pela IA; ele também precisa ser compreendido, discutido e decidido por pessoas. Em domínios específicos, como seguros e sinistros em um banco, essa documentação se torna indispensável para preservar significado e evitar interpretações superficiais. A IA pode usar esses documentos como contexto, mas eles não deixam de ser documentos humanos.

### ADRs como ponte entre IA e pessoas
ADRs (`Architecture Decision Records`) registram decisões arquiteturais de forma explícita, incluindo contexto, escolha feita e implicações. Eles são úteis para a IA porque tornam visíveis restrições e padrões que devem orientar a implementação; ao mesmo tempo, são úteis para pessoas que precisam entender por que o sistema foi desenhado de determinada maneira. Quando um diretor, gerente ou arquiteto precisa avaliar o software, o ADR reduz dependência de memória informal e acelera a tomada de decisão. Ele serve, portanto, como ponte entre execução automatizada e governança técnica.

### Produto e domínio como base da especificação
A documentação forma o produto antes de o código existir, porque é nela que o domínio, as regras e a intenção do sistema ganham estrutura verificável. Em áreas com regras densas, como sinistros em seguros, o maior risco não é escrever um `if` incorreto, mas modelar o problema de forma errada desde a origem. A IA implementa aquilo que o artefato descreve; se o domínio estiver mal representado, a implementação será fiel ao erro. Revisar especificações é, portanto, revisar o próprio entendimento do produto.

## Transcrição

**[00:01]** Bom, eu acho que você, tendo outras disciplinas comigo, sabe o quão importante eu acho que as documentações são, tanto para utilizar como contexto para a inteligência artificial, mas também para nós desenvolvedores, para nós humanos. O que você vai perceber é que grande parte da sua função daqui para frente vai ser gerar documentação. E depois, a sua outra grande parte do seu trabalho vai ser revisar a documentação. E a outra parte vai ser revisar a documentação. E a outra parte vai ser revisar a documentação. Você vai ser uma pessoa que vai revisar muitos arquivos markdowns aí pra você. Por que eu estou dizendo isso? Porque o que vai acontecer, tá?

**[00:52]** é que nós vamos começar a cada vez mais entrarmos em fluxos de trabalho, tá? E esses fluxos de trabalho, no final das contas, eles tendem a fazer com que a gente dê next. E o que é esse next? Gerar o novo set de tarefas, gerar a especificação da próxima funcionalidade. E o grande problema é que quando a gente quer dar esse next para ir para o próximo passo, sem revisar aquelas tarefinhas que ela gerou automaticamente para a gente, simplesmente vai gerar um efeito cascata que aquilo que você tinha planejado no começo Quando chegar ao fim, com todas as tarefas organizadas que você passou pela inteligência artificial, você vai ter tudo, menos o seu produto funcionando. E é isso que a gente tem que tomar cuidado. Grande parte dos nossos problemas e processos que a gente tem de desenvolvimento com sistemas e workflows, trabalhando com IA hoje em dia, É a parte de revisão. Mas o mais louco de tudo, que é o que eu estou percebendo cada dia mais, a revisão não vem necessariamente só da revisão do código. Na realidade, a revisão das documentações, das tarefas, daquilo, das especificações que estão indo para lá, elas são mais importantes do que o código. Por quê?

**[02:21]** Porque uma vez que as tarefas estão claras, o que vai ter que ser feito, cada dia mais o código da IA está ficando melhor. E o mais louco é, ah, eu não gostei do código, vai ter um outro agente de Code Review que vai melhorar o código. Não gostei, tem um outro agente de simplificação de código que vai lá e vai simplificar o código para ele ficar melhor. Então, eu não estou mais tão preocupado com qualidade de código. Wesley, mas como assim você não está preocupado? É lógico que eu estou preocupado, eu não quero sair, eu não quero que as minhas aplicações tenham um monte de código redundante, códigos duplicados, com más práticas de desenvolvimento. Obviamente que não, mas uma vez que eu consigo trazer instruções, trazer contexto, trazer regras, guidelines para a minha IA, eu tenho uma certeza muito forte que a chance dos códigos que ela for gerar serem melhores do que os códigos que eu geraria é muito grande, inclusive. Os códigos que a IA gera hoje em dia superam demais os códigos que eu mesmo fazia. Então, cada dia a mais a gente vai perceber que a qualidade de código que a IA vai desenvolver vai ser muito bom. Obviamente, você vai ter que ensiná-la ao longo do tempo e a gente vai falar sobre isso também aí pra frente. Mas o grande ponto é A documentação, artefatos, são as fontes da verdade. Se você passar algo errado para a IA, ela vai fazer errado. E o problema é que grande parte das pessoas estão passando coisas erradas para a IA porque estão utilizando kits, frameworks ou diversas coisas que dão vontade de você dar um next. E quando você dá um next, o que acontece? A IA vai começar a programar aquilo que foi falado para ela. Então,

**[04:09]** você tem que entender que existem dois tipos de documentação que vão ser importantes e que são importantes para a gente hoje em dia nos projetos. Uma documentação é a documentação para a IA. E o que significa isso? Normalmente, são documentos, especificações para o controle da própria IA, para ela continuar a olhar o progresso dela, para ver o que ela fez, para ver o que ela não fez, se ela já revisou, se já teve checkpoint, quais são os documentos iniciais e tudo mais. Agora, tem outros documentos que são extremamente importantes para nós humanos, e, obviamente, com esses documentos, a gente consegue utilizar para, inclusive, especificar, melhorar o comportamento da inteligência artificial. Ah, Wesley, para que hoje em dia essa IA consegue explorar tão bem o meu código fonte?

**[05:04]** eu preciso criar Architectures Decision Records, ADRs. Cara, ADR não é só para IA, é para você também. O seu software, você precisa... Imagina, chegou um gerente, chegou um diretor da empresa, eu quero entender como é que o software está rodando, eu preciso dessas informações, eu preciso tomar decisões, eu preciso sentar com arquitetos, eu preciso ter ideia, eu preciso de dados. E hoje em dia, é mais fácil conseguir fazer isso a partir da inteligência artificial. Mas, obviamente, tem documentos que a gente vai fazer muito mais para a gente, porque a gente precisa ler e a gente precisa entender, principalmente quando são coisas de domínios muito específicos. Imagina que você trabalha num banco na área de... seguros e na área da parte de sinistros, imagina quanta informação de regras de negócio que estão ali, tá? Isso não é só pra IA. Então, é importante que você saiba que vão ser documentações, existem documentações que, obviamente, são geradas ali claramente pra IA se virar e tem documentações claramente que são pra gente documentar.

**[06:10]** Inclusive, a partir dessas documentações, a gente vai formar o nosso produto e, a partir do produto, é aquilo que a IA vai desenvolver para a gente. Fechou? Então, é isso aí, galera!

---

← [Paralelização](../m01-introducao/fc08-m01-a03-paralelizacao.md) · [Arquitetura de Software e solução](../m01-introducao/fc08-m01-a05-arquitetura-de-software-e-solucao.md) →
