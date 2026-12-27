---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Design system"
aula: 18
titulo: "Sincronizando globals.css com o Figma"
duracao: "19:53"
status: transcrita
conteudo_id: 17936
video_id: "a9ffe7b2-4dc1-4ebe-893f-3e53a9ae90f0"
temas: []
---

# Sincronizando globals.css com o Figma

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Design system](fc08-m09-projeto-pratico-workflow-base-design.md)

← [Instalação e configuração do shadcn](../m09-projeto-pratico-workflow-base-design/fc08-m09-a17-instalacao-e-configuracao-do-shadcn.md) · [Criando botão com o novo design system](../m09-projeto-pratico-workflow-base-design/fc08-m09-a19-criando-botao-com-o-novo-design-system.md) →

## Resumo da plataforma

### Reauditoria do `globals.css` após a instalação do shadcn
A instalação do shadcn pode alterar o `globals.css` de forma estrutural, inclusive trocando valores hexadecimais por `oklch`, adicionando variáveis novas e introduzindo convenções que não existiam no design system original. Quando isso acontece, a auditoria anterior deixa de ser suficiente, porque o arquivo-base mudou e o risco de drift aumenta. Retomando a sincronização de tokens já estabelecida, o ponto central aqui é refazer a auditoria para validar se os valores continuam compatíveis com o Figma e se as novas inserções respeitam o padrão do projeto. Se a fonte da verdade continua sendo o Figma, qualquer ajuste automático do shadcn precisa ser revisado antes de ser aceito.

### Escolha do formato de cor como decisão de projeto
`oklch`, `rgb` e hexadecimal são apenas representações diferentes da mesma intenção de design; o formato correto é o que o projeto decidiu padronizar. Quando o Figma e o CSS trabalham com hexadecimal, manter esse formato reduz conversões desnecessárias e simplifica a comparação automática entre tokens. A skill de auditoria pode ser adaptada para converter formatos, mas isso só vale a pena quando o design system já foi modelado em outro padrão. Se o projeto já nasceu em hexadecimal, preservar esse formato no `globals.css` torna a auditoria mais direta e evita ambiguidades na validação de drift.

### Preservação da estratégia de tema com `@media`
O shadcn pode introduzir um bloco `.dark`, mas isso não precisa ser aceito se o projeto já usa `@media` como estratégia de dark mode. A regra importante não é qual abordagem a biblioteca prefere, e sim manter consistência entre `:root` e o bloco de tema escuro adotado no projeto. Quando `:root` e `@media` deixam de refletir os mesmos tokens semânticos, surgem divergências entre light e dark que não aparecem imediatamente no componente, mas quebram a fidelidade do sistema. Por isso, a auditoria precisa verificar não só valores isolados, mas também a simetria entre os dois temas.

### Relatório de auditoria como filtro de mudanças automáticas
O relatório de auditoria não serve apenas para apontar erro; ele separa o que pode ser mantido do que precisa ser revertido. Nesse caso, ele confirmou a restauração dos hexadecimais, a remoção do bloco `.dark` indesejado e a limpeza de estruturas que deixaram de fazer sentido após a padronização. Ao mesmo tempo, destacou pontos de atenção como fonte, `ring` e `radius`, que exigem decisão de design e não apenas correção mecânica. Esse uso do relatório evita aceitar cegamente mudanças produzidas pela biblioteca ou pela IA.

### Fonte tipográfica e tokens adicionados sem aderência ao design system
Quando a base passa a usar Geist em vez de Inter, o problema não é técnico, e sim de desalinhamento com os tokens definidos no design system. O mesmo vale para variáveis como `font-reading` criadas sem uso real ou sem correspondência no Figma. Mesmo que um token pareça inofensivo, removê-lo ou mantê-lo exige critério: se ele não pertence ao sistema, gera ruído; se pode ser usado por componentes futuros, removê-lo cedo demais pode quebrar consistência depois. A decisão correta depende de manter o CSS preparado para os componentes sem abandonar a fonte da verdade do design.

### `radius` gerado pela biblioteca versus `radius` definido no Figma
O shadcn pode criar uma escala derivada de `radius` com cálculos para `sm`, `md` e `lg`, mas isso só é válido se essa escala coincidir com a faixa já definida no Figma. Quando um botão passa a usar `radius-medium` gerado pela biblioteca, ele pode ficar visualmente fora do padrão mesmo que o código continue funcional. Há duas saídas coerentes: adaptar o Figma ao novo padrão ou substituir o padrão da biblioteca pelos valores já existentes no design system. Como o Figma foi mantido como fonte da verdade, a escolha correta é alinhar o código aos tokens do Figma, não o contrário.

### Ambiguidade semântica em tokens de `link`
Um token como `colors/link` pode parecer suficiente, mas ele mistura papel semântico com valor primitivo e abre espaço para interpretações erradas na automação. O problema ficou evidente quando light e dark acabaram apontando para variantes invertidas de `link-light` e `link-dark`. A correção mais robusta é mover essa definição para uma faixa primitiva de blue e fazer os temas light e dark referenciarem pontos específicos dessa escala, como 700 e 500. Assim, o primitivo deixa de carregar semântica de tema, e o tema passa a ser o lugar correto para decidir qual valor usar.

### Ajuste simultâneo no Figma e no CSS
Quando a estrutura dos tokens muda, não basta alterar só o `globals.css`; o Figma também precisa refletir a nova modelagem. Nesse caso, a criação de uma faixa blue nos primitivos e o remapeamento de `link` nos temas eliminam a duplicação de cores específicas e reduzem confusão na leitura pela IA. O ganho não é apenas organizacional: a sincronização futura fica mais previsível, porque o token semântico passa a apontar para um range estável em vez de depender de nomes ambíguos. Isso melhora tanto a auditoria quanto a implementação automática de componentes.

### `@theme inline` e geração de classes utilizáveis
Retomando a aplicação dos tokens no Tailwind, o que é definido em `@theme inline` pode virar classes e variáveis consumíveis pelo projeto, enquanto nem toda variável solta no CSS entra nesse fluxo. Por isso, manter `color-link` como referência semântica continua útil mesmo quando o valor real vem de uma faixa primitiva blue. O tema define o valor final por contexto, e a classe gerada preserva uma API estável para os componentes. Essa separação entre primitivo, token semântico e classe gerada evita acoplamento direto entre componente e valor bruto.

### Auditoria final antes de seguir para os componentes
Depois de ajustar formatos, temas, fontes e ranges de cor, a auditoria de tokens confirma se Figma e CSS realmente voltaram a ficar sincronizados. Esse passo é especialmente importante quando parte da mudança foi feita diretamente no código e parte foi refletida no design. Só depois dessa validação faz sentido avançar para revisar componentes como o botão, porque eles dependem de tokens corretos para herdar o visual esperado. Sem essa checagem final, o componente pode parecer certo localmente e ainda assim estar construído sobre uma base inconsistente.

## Transcrição

**[00:00]** Nesta aula, nós vamos ajustar o globals .css, porque depois que nós instalamos e configuramos o ShadCN, ele adicionou aqui o workout e adicionou variáveis, nós precisamos refazer uma auditoria para ver se isso tudo está ok. Então, como eu falei, você que vai definir o padrão das cores, que é o que fez aqui as mudanças principais, Você não é obrigado a trabalhar com o ocult, pode trabalhar com o RGB, com o hexadecimal, como você preferir. Nós vamos manter o padrão de hexadecimal, mas se eu quisesse trabalhar com esse padrão, nós poderíamos mudar ali a skill de auditoria, que ela pega o hexadecimal que está lá no Figma.

**[00:46]** Se você não tem o design system já feito com o ocult, se você tem o hexadecimal, você consegue fazer a conversão para o padrão. Então já poderia gerar auditoria com essas conversões. E aí já analisaria ali o drift, se eu tenho a propriedade já definida aqui, eu vou analisar o valor de card com o valor do arquivo para ver se eles são iguais. Tem até a skill já pronta para fazer isso, você pode montar também um JavaScript, um script Python para fazer essa mudança. Eu vou passar esse prompt que eu já fiz antes para que a gente possa ganhar tempo. Eu falei que depois da instalação do ShadCN, ele modificou o globals .css alterando os valores das variáveis de hexadecimal para o calc.

**[01:34]** Eu quero manter o hexadecimal das variáveis, os valores já existentes e para as variáveis adicionadas manter também o hexadecimal. Eu quero que você mantenha o arroba mídia do dark e não deixe o dark adicionado, porque uma mudança que ele fez, ele não fez nada aqui no arroba mídia que nós estávamos mantendo, ele criou esse dark, eu não quero que ele utilize ele, eu quero sempre manter esse trecho. Então eu estou falando que é para manter o arroba mídia. O root e o mediaDark precisam estar sincronizados, então faço uma auditoria para não acontecer drift entre os temas. Identifique possíveis discrepâncias na nova configuração do globals e faça um relatório de tudo.

**[02:25]** Então, vamos dar um enter. Ele já vai fazer algumas modificações e vai mostrar outras questões que nós poderíamos fazer essas mudanças. Vamos aguardar. Pronto, temos aqui... todo o relatório de auditoria, vamos começar aqui de cima, então ele sincronizou as variáveis, tudo agora, não temos mais o walkout, só colocar ok, não temos mais nada, então ele resgatou o hexadecimal, removeu aqui um custom variante aqui em cima que não era necessário mais, uma vez que nós não temos mais o bloco, o dark, ele foi totalmente removido, então nós estamos mantendo os mesmos blocos, exceto esse aqui de baixo que foi criado novo, que é apenas uma forma mais sofisticada de aplicar as coisas.

**[03:19]** Restaurou o valor do background for a grout. Então, tudo Isso aqui foi corrigido. Pontos de atenção. Ele está usando o Geist como fonte. Eu quero que seja o Inter, Então isso aqui vai ter que ser corrigido. Duas fontes, Samps. Nós vamos ter que adicionar isso. Tem a questão aqui da cor do ring. Vou pedir para ele preparar uma listagem de coisas que deveriam ser corrigidas.

**[04:10]** Nós já tivemos um vislumbre aqui, Fica mais fácil do que ficar olhando isso. Mas a fonte é uma coisa. Tem aqui o Radius também, que ele acabou adicionando. Esse Radius aqui é novo, ele não faz parte... lá do Figma. E ele vai acabar utilizando esse valor como referência aqui no Teaming Line. Ele pega e faz um cálculo que é para um Reduce Small, Médio, Large. Então ele faz a multiplicação do valor por uma porcentagem. Isso aqui é ok. O problema é que nós estamos utilizando a nossa faixa. Então são essas correções que nós precisamos fazer.

**[04:58]** Nós estamos utilizando essa faixa aqui de radius. E aí a questão, eu vou utilizar o padrão, então eu teria que transcrever isso lá no Figma, mudar todos os meus elementos, fazer os ajustes. Ok, isso dá um pouquinho de trabalho e tem que tomar cuidado para que tudo seja modificado, que a IA não deixe nenhuma ponta solta. Ou eu pego o meu padrão e faço a adaptação. Para a forma que está aqui, porque esse Radius provavelmente já deve estar sendo utilizado já no botão. Vamos ver se tem um Radius aqui. Olha só, tem um Radius Medium aqui que está sendo utilizado. São quatro lugares.

**[05:45]** A questão é que o botão vai ficar fora do padrão do Figma. Então tem que fazer essa padronização aqui. Eu poderia, sem fazer a mudança no Figma, pegar esse median de uma das variáveis que estão aqui, para que se possa manter o mesmo padrão. Ou fazer com que, dentro aqui do botão também, nós usemos os nossos valores, e não os valores que ele está propondo. Então, são esses pontos... Que acabam causando essas interferências no resultado final. Aqui nós temos uma biblioteca que está adicionando componentes, organizando para a gente, usando classes pré-definidas, que não estão condizentes com o que nós já definimos.

**[06:38]** Pronto, agora já temos aqui o relatório, Só que ele ficou um pouco desalinhado por conta de fazer o resize, quebrou o Cloud Code. Vamos ver aqui agora. Temos as correções a serem feitas. Então, fontes -sams vai ser Inter, Correção sugerida. Na verdade, ele já está fazendo as correções. Vou colocar aqui, faça as correções sugeridas.

**[07:24]** Depois a gente faz a revisão, é mais fácil. Ele preferiu me fazer as perguntas. Então, para a fonte -Sams, nós vamos utilizar o Inter. Será que os outros também vão acabar fazendo perguntas? Na verdade, eu acho que os outros não. Então, ele vai lá no layout .tsx e vai manter o Inter. Agora, aplicando as correções. Vou adicionar comentários, isso aqui não tem grande relevância. O importante é que a fonte -Sense seja aplicada para o Inter, ele pode usar o Geist como fonte monoespaçada, acho que é uma fonte desse tipo. Exatamente. A fonte SAMS está alinhada. O font -reading foi removido. O que ele removeu?

**[08:30]** Ele escolheu fazer essa remoção. Adicionado pelo chat CN sem uso na base atual. Isso aqui tem que tomar cuidado porque nós temos que manter. O que mais que quebrou aqui foi só essa parte. Vamos manter. Não quero que ele retire, não, porque provavelmente algum componente vai acabar utilizando, mas fora isso, ele fez essa modificação, ele adicionou mais comentários do que fez correções. Pronto, ele restaurou.

**[09:17]** Restou mais alguma coisa? Enquanto ele está analisando, vamos ver aqui um exemplo, no caso do Radius, o que seria mais adequado para a gente não fazer mudanças lá no Figma. Seria uma escolha? Não, eu quero manter o Figma como fonte da verdade, ele que define as coisas. Eu posso não trabalhar com essas configurações aqui, posso removê-las, não faz sentido utilizá-las, porque nós queremos que seja utilizado as nossas, o nosso Radius. Então, tem aqui o Radius de cima, que esse aqui também sairia. Pronto.

**[10:18]** Então, do que restou? Tecnicamente, tudo está fechado. Paleta de cores. Ring. Tinha falado uma questão aqui do Ring e também do link. Temos o Ring e o link para o Light. Para o Dark também temos a mesma coisa. Ele vai adicionar isso aqui. Poderia ser uma cor... Eu deixei alguns ajustes para que também vocês possam pegar e fazer o exercício de melhorar o design. Ele está apontando aqui para o Teaming Line que vai ser utilizado de forma única para ambos os temas.

**[11:07]** Ele está pegando aqui o Link. Então, eu tenho essa cor aqui do Link do Light e o Dark também, eu tenho a mesma coisa. Isso aqui pode ter um problema. Vamos pegar aqui o Figma. Eu tenho aqui os Primitivos e a parte de Link. Então, eu tenho a cor para o Link Light e o Dark. Como está colocado aqui. Então, como eu tenho colors link, isso aqui pode ter um entendimento diferente pela IA. Então, isso aqui seria uma boa correção. Então, uma vez que a gente está fazendo toda essa adaptação, nós poderíamos fazer uma correção de...

**[11:59]** Eu quero adicionar um range de blue nos... primitivos do Figma e não teríamos mais a cor Link e LinkDark, mas no tema LightDark pegando do mesmo X do Range. A questão é, eu acredito que ele vai entender, que a gente vai criar aqui um Range Os primitivos, não vamos ter mais essas duas cores, então nos temas a gente vai apontar pro range ao invés de ter esses dois primitivos, porque aí nós não vamos ter mais esse valor aqui, ele vai pegar exatamente desse range que já está aqui.

**[13:20]** Porque aí na hora de fazer a ligação aqui com o tema, nós estamos fazendo no momento a ligação do... inclusive até o contrário. Isso aqui também pode gerar um mau entendimento. O Light está sendo o Link Dark e o Dark está sendo o Link Light. Então aqui viria uma cor do range. Eu não preciso adicionar, porque o primitivo fica sem esse entendimento de... Está vendo que aqui nós não temos uma preocupação com elementos do nosso design? Essas aqui são questões que ainda estão presentes que poderiam ser melhoradas. Então, vamos colocar aqui um Enter para ele, para que ele faça essa correção.

**[14:26]** E aí depois nós fazemos a auditoria e melhoramos essa parte do design também. Eu acho que não tem mais nenhuma outra questão a ser feita. Aí depois dessa modificação, o que nós precisamos fazer... sempre com esses componentes personalizados adicionados pelo ChatCN, uma auditoria neles para que as classes do Tailwind sejam as corretas. Aí ele está perguntando como nós vamos definir os valores de hexadecimal, eu vou colocar para ele propor a escala, já utilizando esses dois valores atuais, e aí para o mapa do Link, Light 700 e Dark 500. Então, ok.

**[15:22]** Aí é que eu acredito que ele deva pedir o link do Figma, porque acho que na interação, a não ser que eu tenha rodado alguma coisa no histórico, Pronto, ele já fez aqui as mudanças, só que para você poder sincronizar no Figma, cole esses dois valores, Na verdade eu não quero fazer isso. Se eu tenho inteligência artificial, quero que ela seja utilizada. Aqui está o link. Aplique as mudanças no design. Mas enquanto ele está fazendo, vamos olhar o blue que ele adicionou.

**[16:08]** Então nós temos aqui as faixas. E agora o color link está apontando para a variável link, que aí sim vai estar correto, porque aqui no dark nós temos também o link, no caso o ring. A questão é traduzir. Isso de forma correta. Aqui temos o 700, ele poderia até ter utilizado, porque ele não vai conseguir utilizar os valores, né?

**[17:06]** Porque eu estou no tema, no inline que eu tenho os valores aqui, mas já como uma melhoria ele vai acrescentar, vai fazer a ligação lá. Preciso selecionar o layer para retornar o contexto. Na verdade é a mudança. Precisa ser feita em variáveis nos primitivos e também no tema light e dark lá. Ok, ele retornou aqui o resultado. Eu só quero verificar se tem um dark link. Link dark, na verdade, eu acho que estava. Não temos mais aqui.

**[17:52]** Ok, então agora vamos ver a mágica acontecendo. Vou até abrir variáveis novamente. Será que temos aqui a faixa de azul? Olha só, temos aqui. O azul, então, o que vai mudar agora no tema é que o link tem que estar conectado com as cores, que são as cores corretas de hexadecimal. Então, são essas adaptações que precisam ser feitas. E aí, para fazer o gran finale, eu ainda tenho aqui 13%, estou no Opus, nós podemos utilizar o... auditoria de token, porque aí vai validar de fato se as cores azuis estão ok e também ver drifts que possam existir.

**[18:44]** Aí ele vai fazer as atualizações pertinentes. E olha só, estamos no Figma e CSS 100% sincronizados, porque a mudança que já foi feita aqui anteriormente direta... Já estava de acordo com o Figma. Nós mudamos o Figma de acordo com o que já estava aqui. Então agora os temas podem definir o seu link, mas vamos ter o color link como referência, porque isso aqui vai acabar virando uma classe, enquanto a variável em si não. Porque tudo que a gente define aqui em Theme vai acabar virando uma variável de dados prefixos. que é definido aqui nesse, tanto esse root quanto lá o dark. Não, Então na verdade nem precisamos chamar aqui o Figma Apply, já está tudo ok.

**[19:41]** Então fizemos a nossa mudança, adaptamos o Global CSS de acordo com as mudanças do ShadCN. Falta agora fazer a adaptação do botão.

---

← [Instalação e configuração do shadcn](../m09-projeto-pratico-workflow-base-design/fc08-m09-a17-instalacao-e-configuracao-do-shadcn.md) · [Criando botão com o novo design system](../m09-projeto-pratico-workflow-base-design/fc08-m09-a19-criando-botao-com-o-novo-design-system.md) →
