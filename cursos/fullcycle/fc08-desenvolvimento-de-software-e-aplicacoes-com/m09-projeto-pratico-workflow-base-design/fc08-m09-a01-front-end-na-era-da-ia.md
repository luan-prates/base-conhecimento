---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Design system"
aula: 1
titulo: "Front-end na era da IA"
duracao: "13:50"
status: transcrita
conteudo_id: 17919
video_id: "de88e971-a675-4363-8a02-c62e0bf52118"
temas: []
---

# Front-end na era da IA

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Design system](fc08-m09-projeto-pratico-workflow-base-design.md)

← [Feedback da fundação de IA pós implementação](../m08-projeto-pratico-workflow-base/fc08-m08-a26-feedback-da-fundacao-de-ia-pos-implementacao.md) · [Overview de ferramentas de design](../m09-projeto-pratico-workflow-base-design/fc08-m09-a02-overview-de-ferramentas-de-design.md) →

## Resumo da plataforma

### Front-end pré-IA: handoff manual e retrabalho
O fluxo tradicional de front-end começava no designer, que produzia mockups no Figma ou em ferramentas similares e entregava um artefato estático ao desenvolvimento. Esse artefato podia ser uma screenshot, um HTML com CSS básico ou outro formato de referência visual, mas a implementação ainda exigia tradução manual para código. O desenvolvedor media espaçamentos, cores e proporções visualmente, o que introduzia perda de fidelidade entre design e interface final. O resultado era um ciclo caro de QA visual e retrabalho até que a tela ficasse aceitável.

### Design tokens e design system na transição
Design tokens não são um conceito de IA; eles são a base estruturada de um design system. Cores, tipografia, espaçamentos e outras propriedades visuais passam a ser representados como variáveis reutilizáveis, o que facilita consistência, manutenção e criação de temas. Essa tokenização exige esforço inicial maior, porque o design precisa ser organizado em propriedades explícitas em vez de apenas desenhado visualmente. Em troca, o front-end deixa de depender de interpretação pixel a pixel e ganha uma fonte mais precisa para implementação.

### Primeira onda com IA: leitura do design e geração assistida
Na primeira integração relevante com IA, o Figma continuava sendo o ponto de partida, mas o handoff manual era reduzido porque a IA conseguia ler o contexto da interface. Com MCPs e tools como `GetDesignContext` e `GetScreenshot`, o agente acessa estrutura, componentes, cores e recortes visuais da tela para gerar HTML ou componentes correspondentes. O desenvolvedor deixa de reconstruir tudo a partir de inspeção visual e passa a validar o resultado no browser. Essa etapa ainda dependia de revisão humana, mas eliminava boa parte da burocracia entre design e implementação.

### Limitação da primeira onda: agente de segunda classe
Nessa fase intermediária, a IA tinha acesso apenas de leitura às ferramentas de design. Ela conseguia capturar contexto e transformar referência visual em código, mas não podia escrever de volta no Figma nem criar ou editar artefatos diretamente. Isso caracteriza um agente de segunda classe: útil no processo, porém restrito nas permissões e incapaz de comandar o fluxo inteiro. O centro do processo ainda era a ferramenta de design, não o agente.

### Terceira era: inversão do fluxo
A mudança decisiva acontece quando o ponto de entrada deixa de ser o Figma e passa a ser a intenção humana expressa em um PRD, ticket, prompt ou print. O agente de IA recebe essa intenção, planeja a UI e gera o design na ferramenta escolhida, em vez de apenas ler um design já pronto. Retomando o design system já estabelecido, ele funciona como convenção operacional para orientar essas gerações com consistência. O artefato visual deixa de ser origem obrigatória e passa a ser uma consequência do processo conduzido pelo agente.

### Agente de primeira classe
Um agente de primeira classe tem plenos direitos sobre a ferramenta: ele lê, escreve, cria documentos e executa o fluxo completo sem a limitação anterior. Em termos de software, isso se aproxima da ideia de `first-class citizen`, algo tratado como elemento plenamente suportado pelo sistema. Quando a IA ganha esse nível de acesso, o Figma deixa de ser protagonista e passa a atuar como plugin ou interface substituível dentro de um pipeline maior. O controle do processo migra da ferramenta para o agente.

### Design como documentação operacional
Quando o agente gera a UI e depois implementa o front-end, o design deixa de ser apenas uma peça de handoff e passa a funcionar como documentação que apoia novas etapas automatizadas. O mesmo contexto visual serve para gerar código, testes e validação no browser em poucos minutos, com revisão humana ao final de cada iteração. Isso encurta o ciclo entre intenção, representação visual e implementação funcional. O ganho principal não é eliminar revisão, mas reduzir drasticamente o custo de chegar a uma versão revisável.

### Redefinição do papel do desenvolvedor
O desenvolvedor continua central, mas deixa de atuar apenas como executor de uma etapa isolada do pipeline. Com convenções bem definidas, documentação de design system, MCPs e agentes integrados, ele consegue produzir design estruturado mesmo sem ser especialista em Figma. Isso amplia sua responsabilidade e reduz a separação rígida entre front-end, back-end e design operacional. O valor profissional passa a estar menos na limitação por função e mais na capacidade de orquestrar ferramentas, validar resultados e conduzir o processo inteiro com IA.

## Transcrição

**[00:00]** Nesta aula, nós vamos falar sobre front-end na era da IA. Nós já vimos as mudanças para back-end, desenvolvemos uma feature completa, configuramos fundação de IA, vimos como mudou. E para front-end mudou demais. E entender os porquês e onde nós estamos hoje vai te abrir a cabeça para como você tem que desenvolver o front-end no seu dia a dia. Quais ferramentas, a forma que você deve agregá-las no seu workflow. Nós vamos agregar esse processo também para desenvolver o nosso StreamTube, o nosso projeto prático. Aqui nós temos três eras que simbolizam como o front-end era antes da IA, teve uma mudança na primeira onda e é onde nós estamos hoje.

**[00:54]** Então essa parte aqui é como nós usávamos antigamente, quando os... quando os Maias ainda acendiam o fogo. A primeira integração, que é essa parte do meio, quando tivemos as primeiras integrações com IA dessas ferramentas de design. E essa terceira aqui, como nós estamos hoje. Então, vamos aqui para a área de pré-IA. Tudo começa com um designer. Normalmente não é o dev, mas o dev pode ter esse conhecimento. O designer vai fazer o mockup das telas no Figma ou qualquer ferramenta similar, gastando X dias, semanas ou meses. Esse trabalho aqui é bem complexo. Então, ele fazia a entrega do artefato estático. Poderia ser screenshots, um HTML já com CSS básico, enfim, nós temos várias opções.

**[01:52]** Mas a partir disso aqui poderíamos ter algum tipo de inspeção, algumas ferramentas no meio, como Slack, como Gira, nesse processo. O Figma, por exemplo, se integra com essas ferramentas para que você possa ter um design colaborativo. Mas no final das contas, o dev recebia esse artefato estático e começava a medir os pixels no olho. Na verdade, nós podemos falar também sobre essa parte de tokens aqui. Eu coloco uma atenção porque tokens não têm nada a ver com IA. É porque nós temos um conceito, design system, que são os design system tokens, ou design tokens, que são as propriedades do design, as variáveis, as cores, tamanhos de fonte, esse tipo de coisa, tudo isso é chamado de tokens.

**[02:42]** Então, o dev tinha que medir tudo isso no olho, demorando um pouco de tempo. Então, se tinha perda de fidelidade, muita perda, dependendo de como o design foi construído, de como o dev entende essa tradução, mas aí o dev gerava ali o HTML, CSS, JavaScript, componente a componente, demorando também X dias, semanas, ou até muito mais tempo que isso. Mas no final, se tinha um QA visual, um designer apontava as divergências, o dev ia corrigindo. Então, ia ter que ir no processo de retrabalho, ir fazendo um loop até que esse design ficasse aceitável. Vamos pegar aquela parte ali.

**[03:30]** Ela está escondendo essa primeira. É apenas um resumo dela. Ah, gera arquivo estático, passa de novo, aí tem que... fazer determinadas mudanças. Então, tudo isso aqui é burocrático, é maçante e não é produtivo. Gasta-se muito tempo e dinheiro para construir um front-end dessa forma. Foi aí que veio a primeira era, na verdade, a segunda era, mas é a primeira era com integração de IA. Ela eliminou esse handoff manual de ter que ficar... O designer passando para o dev as coisas e também essa tradução de pixel a pixel. Vamos ver como foi essa primeira onda. O designer construía o design system, que é a abreviação aqui de DS, totalmente tokenizado, ou seja, voltado para as variáveis, para as propriedades, ficando fácil mudar as coisas, criar temas, enfim. Então, isso demorava até mais...

**[04:34]** tempo que esse aqui primeiro, se ele não fosse estruturado, porque tokenizar o design, criar essas propriedades, ligar com tudo, dá um pouquinho de trabalho. Mas daqui para frente mudou, eu não tenho mais esse handoff. O dev pode usar MCPs como o MCP do Figma, nessa época que já era muito legal, porque eu poderia acionar tools como o GetDesignContext, que me dava todo o contexto, do design daquela tela. Então, imagina que aquela tela lá tem um botão, tem um formulário, tem as cores. Esse Get Design Context dá todas essas informações.

**[05:22]** E também tem o Get Screenshot, que tira um print da área que você quer. Então, a partir disso, a IA consegue pegar todo esse contexto, e criar os componentes ou criar ali os elementos HTML que são necessários. Então, aqui, basta que o desenvolvedor faça uma validação no browser. E, obviamente, pode-se ter mais pessoas fazendo uma validação. Então, vê que todo esse processo do handoff, essa troca de bola, passar para frente, acabou, porque o dev já acessa diretamente o Figma.

**[06:10]** Através da IA e ela já faz o processo. Então, nessa segunda era, nessa primeira onda de integração, nós tínhamos essa captura das informações através da IA. Não podíamos fazer o design através dela. Não tínhamos como fazer escrita nessas ferramentas. O Figma tinha essa restrição. As tools do... MCP era apenas de leitura. Então tivemos uma mudança na terceira era que é a inversão do fluxo. O Figma deixou de ser o ponto de entrada, que é que mesmo na primeira interação, na primeira era com a IA e antes da IA, tudo começava no Figma.

**[06:59]** Agora na terceira era, não, porque os agentes de IA se tornaram agentes de primeira classe. Nós vamos entender isso daqui a pouco. Mas os agentes de IA se tornaram protagonistas no processo. Então, não preciso mais começar nessa terceira era o desenvolvimento no Figma. Eu, humano, descrevo a intenção. Passando um PRD, passando um ticket, um prompt, um print que eu tirei de algum lugar, peço para o meu agente de IA planejar e gerar a UI. Que vai acabar gerando o design na minha ferramenta.

**[07:49]** Seja Figma ou seja outra ferramenta. Olha a diferença em relação ao que a gente tem aqui em cima. Poxa, mas humano, quem é esse humano? Pode ainda ser o designer, pode ser uma pessoa não técnica, ou pode ser você, desenvolvedor. Eu não vou falar das outras pessoas, eu vou falar de você, a redefinição da sua profissão. Imagine você, que não é especialista no Figma, você conseguindo fazer um design estruturado através do seu agente de IA. Se você tiver convenções bem definidas, um documento estruturado de design system dentro do seu projeto, os skills, MCP, você consegue fazer um design com qualidade.

**[08:40]** Não que vai sair sempre perfeito de primeira. Não, não é isso. A questão é que com algumas interações você vai conseguir padronizar. Mas antes você não conseguia fazer isso e agora você consegue. Então, a IA expandiu as suas capacidades. Então, depois disso, eu peço para fazer a implementação. Então, esse artefato do design acaba virando uma documentação que apoia a IA também, além de tudo que nós já temos. Então, o agente vai conseguir fazer o código, os testes, vai validar no browser, tudo isso vai gastar alguns minutos. E aí você vai fazer a revisão e volta nesse processo para que você consiga ajustar o que seja necessário.

**[09:32]** Você vê que o agente de IA é o protagonista, que antes o Figma era o protagonista. Agora o Figma é um coadjuvante, ele é mais um plugin que pode ser trocado, na verdade, a qualquer momento. Então, por isso que nós chamamos essa terceira era de agente de primeira classe ou agente first class, que é esse conceito de cidadão de primeira classe, que é um cidadão, esse conceito é muito usado em programação também, o first class citizen, que é um agente que tem plenos direitos. Na verdade, ele consegue fazer tudo.

**[10:17]** Antes, nessa primeira onda aqui de integração com a IA, na segunda era, ele era um agente de segunda classe, porque ele só conseguia ler as coisas na ferramenta. Agora, ele consegue tanto escrever quanto ler. Então, ele tem totais permissões. Ele pode criar um documento novo de design e fazer tudo do zero. Não tem mais restrições. Então, ele tem plenos direitos em cima dessas ferramentas. A ferramenta como o Figma teve que se redesenhar. Ela teve que permitir esse acesso que antes não era permitido. Nem antes da IA, nem com uma API, você conseguia... ter essa granularidade. Então, a ferramenta prefere que ela seja acessível pelo agente de IA do que as pessoas deixando de utilizar essa ferramenta.

**[11:05]** Então, agora, aqui é o protagonismo. Nós desenvolvemos aqui o nosso back-end e vamos continuar desenvolvendo o front daqui também. Obviamente, essa terceira era não é obrigatória, mas ela muda completamente como as coisas acontecem. O processo de desenvolvimento de front -end se torna muito mais simples. E é aqui agora que eu quero falar sobre a redefinição da sua profissão. Você consegue perceber que o desenvolvedor, na verdade, não é que ele vai morrer, não. O desenvolvedor se torna protagonista quando ele expande suas habilidades. Por quê?

**[11:53]** Antes, provavelmente, mesmo você sendo especialista em front -end, muitos profissionais não são focados em Figma ou Design System. Então agora, com a IA, você consegue fazer um designer e com seus conhecimentos você pode entender mais de Design System e não precisar de um designer. Não é que eu estou querendo eliminar o designer dessa história. Mas agora você consegue ter uma outra responsabilidade que não era sua, conseguindo fazer... muito mais coisas nesse processo de desenvolvimento que antes você era uma engrenagem, uma peça na engrenagem que estava presente ali. Então, eu vejo justamente esse cenário que o desenvolvedor que quer continuar valioso, que quer se adaptar a essa nova profissão, é o profissional que não vai ficar se limitando se é back ou se é front.

**[12:47]** Você vai conseguir desenvolver dos dois lados. Obviamente, sempre você vai ser melhor num lado ou no outro. Mas você não vai se limitar mais. A IA permite que você não faça isso. Então, não negue essas mudanças. Esse é o ponto. Seja o desenvolvedor que consiga desenvolver de todos os lados, que consegue integrar esses agentes de IA com várias ferramentas, consegue fazer lá o conceito que nós temos, o Harners, para que você consiga ser o protagonista desse desenvolvimento. É porque, obviamente, nós temos o agente de IA como sendo a ferramenta principal, mas você é o cérebro. Então, essa redefinição eu acho fantástica.

**[13:35]** Agora você não está mais limitado, deve e ele pode fazer tudo que antes ele não podia. E é isso que o mercado vai exigir de você. Os profissionais que entenderem isso vão ser os profissionais mais valiosos do mercado.

---

← [Feedback da fundação de IA pós implementação](../m08-projeto-pratico-workflow-base/fc08-m08-a26-feedback-da-fundacao-de-ia-pos-implementacao.md) · [Overview de ferramentas de design](../m09-projeto-pratico-workflow-base-design/fc08-m09-a02-overview-de-ferramentas-de-design.md) →
