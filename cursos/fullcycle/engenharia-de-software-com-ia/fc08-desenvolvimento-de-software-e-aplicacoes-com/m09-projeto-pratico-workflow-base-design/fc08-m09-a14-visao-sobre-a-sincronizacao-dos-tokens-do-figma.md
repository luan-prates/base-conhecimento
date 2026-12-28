---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Design system"
aula: 14
titulo: "Visão sobre a sincronização dos tokens do Figma"
duracao: "06:19"
status: transcrita
conteudo_id: 17932
video_id: "99bc187d-71d9-4f43-aa3f-83b5c797f857"
temas: []
---

# Visão sobre a sincronização dos tokens do Figma

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Design system](fc08-m09-projeto-pratico-workflow-base-design.md)

← [Teste falho de puxar tokens do figma](../m09-projeto-pratico-workflow-base-design/fc08-m09-a13-teste-falho-de-puxar-tokens-do-figma.md) · [Skill de auditoria dos tokens do Figma](../m09-projeto-pratico-workflow-base-design/fc08-m09-a15-skill-de-auditoria-dos-tokens-do-figma.md) →

## Resumo da plataforma

### Separação entre auditoria e aplicação
Sincronizar tokens do Figma com o projeto fica mais seguro quando o processo é dividido em duas etapas independentes: auditar e aplicar. A auditoria apenas compara o estado do design com o estado do código e produz um diagnóstico estruturado; a aplicação consome esse diagnóstico para alterar o CSS. Essa separação reduz acoplamento com a stack de front-end e permite reutilizar a etapa de leitura em projetos com Tailwind, Vanilla CSS ou outras abordagens. O ganho principal é visibilidade: antes de mudar arquivos, você sabe exatamente o que divergiu e o que está faltando.

### Figma Audit Tokens
`Figma Audit Tokens` é uma skill de leitura que compara os tokens do Figma com o CSS local, como o `globals.css`, e gera um JSON de auditoria. Esse JSON registra divergências de valor, ausências de tokens no código e referências a estilos agregados do Figma. Como ela não escreve em arquivo algum, sua lógica pode permanecer agnóstica à tecnologia usada para estilização. Retomando o mapeamento entre Figma e CSS já estabelecido, aqui ele vira um artefato verificável e automatizável.

### Drift, missing in CSS e Figma Styles
`Drift` ocorre quando existe correspondência entre um token do Figma e uma definição no CSS, mas os valores não coincidem, como dois hexadecimais diferentes para a mesma propriedade. `Missing in CSS` indica que o token existe no Figma, porém ainda não foi materializado no código, o que sinaliza lacuna de implementação. Já `Figma Styles` funciona como contexto adicional para entender agrupamentos de variáveis e orientar o trabalho no front-end, sem implicar geração automática. Essa distinção evita tratar todo problema como simples substituição de valor.

### Skill de aplicação acoplada à tecnologia
A segunda skill consome o JSON de auditoria e aplica as mudanças no arquivo correto de acordo com a stack adotada, como Tailwind v4 ou Vanilla CSS. O ponto importante é que essa etapa não precisa ser universal: ela pode ser específica para a convenção do projeto, para o formato das variáveis e para a organização dos temas. Com isso, a parte genérica do processo permanece reutilizável, enquanto a parte que escreve código respeita a implementação local. O resultado é um pipeline extensível, no qual cada front-end pode ter sua própria estratégia de escrita.

### Validação por SHA do arquivo CSS
O JSON de auditoria inclui um SHA do arquivo CSS analisado para garantir que a aplicação ocorra sobre o mesmo estado auditado. Se o `globals.css` for alterado manualmente depois da geração do relatório, a skill de aplicação detecta a divergência entre o SHA salvo e o SHA atual e interrompe a execução. Esse bloqueio evita aplicar correções sobre uma base desatualizada, o que poderia sobrescrever mudanças legítimas ou introduzir inconsistências. Em vez de confiar em ordem manual de execução, o processo valida integridade antes de escrever.

### Atualização efetiva dos tokens no código
Quando a skill de aplicação encontra itens em `drift`, ela atualiza os valores já existentes; quando encontra itens marcados como `missing in CSS`, ela insere os tokens ausentes. Depois dessa escrita, o restante da pipeline do projeto continua normalmente: o Tailwind recompila utilitários, e páginas e componentes passam a consumir os tokens atualizados. Retomando o uso de temas já estruturado anteriormente, os valores comuns e os específicos de cada tema permanecem centralizados no CSS. A sincronização, portanto, não substitui o design system; ela mantém sua implementação coerente com a fonte de verdade.

### Ordem do processo no workflow com IA
Antes de iniciar a implementação de novas telas, como um fluxo de autenticação com login e cadastro, vale sincronizar os tokens locais para estabilizar a base visual do projeto. Essa etapa não define escopo nem quebra tarefas; ela prepara o terreno para que os `step implementations` e demais automações trabalhem sobre estilos atualizados. Isso reduz fricção com agentes de IA, que tendem a propagar inconsistências quando o design e o código já começam desalinhados. A sincronização entra como preparação operacional do front-end, não como parte do planejamento funcional.

## Transcrição

**[00:00]** Nesta aula, nós vamos falar sobre a estratégia que nós vamos usar para puxar os tokens do Figma para o projeto. Nós vamos utilizar duas skills, uma para auditoria e outra para aplicar o que é necessário no código, assim nós mantemos independência, inclusive você vai poder criar o seu processo para os seus front-ends. Você vai poder reusar a skill de auditoria que é livre de tecnologias. E implementar a segunda. Nós vamos entender todo esse processo nesta aula. Então, começando aqui, quando nós queremos fazer essa sincronização, teremos uma skill chamada de Figma Audit Tokens, que é para fazer essa auditoria.

**[00:51]** Todas essas duas skills não fazem parte do ecossistema do Figma, elas foram criadas por mim. Então, ela vai comparar os tokens do Figma com o meu CSS local, que no caso é o globals.css. Então, tem lá as variáveis, tem algumas classes. Ela vai fazer essa comparação e emitir um JSON com essa auditoria. Então, teremos itens drift, que pode pegar uma propriedade no meu globals que está com hexadecimal, mas aí lá no Figma... a propriedade correspondente, o token, é um outro valor, então nós teremos essa divergência, nós vamos chamar de drift. Quando temos um token no Figma que não existe no CSS, vai ser esse missing in CSS.

**[01:43]** Inclusive, eu vou até tirar, tem esse BR daqui, fica mais fácil de ver. E teremos um Figma Styles para os estilos, aqueles estilos que nós vimos lá no Figma, que agrupam muitas variáveis. Eles vão servir para que a gente tenha um panorama do que precisa ser feito também no código, mas isso aqui depois não vai ser implementado de forma automática. Nós vamos entender mais detalhes desse processo. A questão é que esse audit aqui é de leitura apenas. Ele não muda nada no meu código. Então, isso aqui pode ser gerado se você está no Tailwind versão 4, versão 3, está no Vanilla CSS, está com qualquer outro framework.

**[02:35]** A questão vai ser a próxima skill, que ela sim vai ser acoplada à tecnologia de CSS que você utiliza. Então, nós vamos invocá-la passando esse JSON. Na verdade, ela já vai ler o JSON de forma automática. E aí ela vai validar e implementar as mudanças nesse CSS. Nós temos um ponto de validação nesse processo que quando esse JSON é gerado ele vai ter também um SHA do arquivo de CSS. Em algum lugar do seu projeto você vai ter um CSS para fazer essa sincronização. Então, esse arquivo JSON vai estar ligado com aquele estado atual do CSS para que depois a gente veja aqui nessa skill, a gente leia o SHA e compare, porque às vezes você pode ter mudado o globals na mão, ele vai falar assim, opa, isso aqui está errado, a auditoria não está sincronizada com o estado que está o arquivo.

**[03:45]** Aí ela já quebra e recomenda que você gere a auditoria de novo. Mas aí, quando nós executarmos um Figma Apply Token Stay Wind versão 4, Então aqui nós poderíamos criar qualquer tipo de skill para o nosso projeto. Figma, Apply, Tokens, Vanilla CSS ou qualquer outra tecnologia, ela vai escrever no arquivo correspondente. Então ela vai chegar na variável, vai atualizar o valor que está em drift. Outros valores também. Ah, tem um token que não está no CSS, vai ser inserido. Então nós teremos... Esse arquivo atualizado, O Tailwind vai fazer o processo dele de gerar as classes e as páginas, Os componentes vão consumir esses tokens que estão ali no CSS.

**[04:38]** E aí teremos tudo via tema, porque tem o tema inline, que vão ter coisas comuns aos vários temas, mas vão ter as coisas também de cada tema. Então, a ideia é essa. Eu preciso que você entenda essa ideia. Então, nós estamos fazendo aqui uma separação de auditoria e de aplicação, permitindo ter visibilidade desse processo e tomar melhores decisões para que a gente não tenha essas fricções que são comuns, ainda mais utilizando a IA. Nós estamos fazendo essas mudanças de uma vez. Nós temos que tomar bastante cuidado. Então, aqui relembrando esse processo que nós estamos fazendo, imaginando que nós vamos fazer a implementação da fase 2 de autenticação, vai ter tela de login, cadastro de usuário e outras telas pertinentes.

**[05:37]** Nós vamos começar, antes de fazer qualquer coisa, atualizo os tokens locais, já deixo preparado para que depois a gente agregue aquele processo de desenvolvimento com os step implementations e etc. Então... Esse processo aqui não vai fazer parte de determinar qual é o escopo a ser desenvolvido, de delimitar as tarefas. Uma parte pode ser feita a qualquer momento, ele vai te dar liberdade, mas a gente faria isso aqui antes e depois planejaria e executaria com a IA para ela poder construir o front-end.

---

← [Teste falho de puxar tokens do figma](../m09-projeto-pratico-workflow-base-design/fc08-m09-a13-teste-falho-de-puxar-tokens-do-figma.md) · [Skill de auditoria dos tokens do Figma](../m09-projeto-pratico-workflow-base-design/fc08-m09-a15-skill-de-auditoria-dos-tokens-do-figma.md) →
