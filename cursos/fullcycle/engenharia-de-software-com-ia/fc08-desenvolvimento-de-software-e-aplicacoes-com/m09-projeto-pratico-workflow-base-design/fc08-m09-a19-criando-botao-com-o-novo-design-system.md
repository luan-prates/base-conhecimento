---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Design system"
aula: 19
titulo: "Criando botão com o novo design system"
duracao: "15:18"
status: transcrita
conteudo_id: 17937
video_id: "368e96c4-c395-4e0d-9e4a-302d2f8e811c"
temas: []
---

# Criando botão com o novo design system

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Design system](fc08-m09-projeto-pratico-workflow-base-design.md)

← [Sincronizando globals.css com o Figma](../m09-projeto-pratico-workflow-base-design/fc08-m09-a18-sincronizando-globals-css-com-o-figma.md) · [Criando regras do design system](../m09-projeto-pratico-workflow-base-design/fc08-m09-a20-criando-regras-do-design-system.md) →

## Resumo da plataforma

### Aplicação do design system ao botão existente
Sincronizar `globals.css` com o Figma resolve a base de tokens, mas não garante que um componente gerado pelo shadcn já esteja fiel ao design system. O botão pode herdar cores corretas e ainda assim ficar incompleto em variantes, tamanhos, estados e detalhes de interação. Retomando a sincronização já validada nas etapas anteriores, o próximo passo é auditar e adaptar o componente em si. Essa primeira adaptação é necessária para transformar um componente genérico em um componente alinhado ao design definido no Figma.

### Uso direcionado do Implement Design
A implementação do botão precisa apontar explicitamente para o componente do Figma e para o arquivo `Button.tsx` no projeto. Um prompt genérico aumenta o risco de alterações fora do escopo, mesmo quando o botão está selecionado. Por isso, a instrução deve deixar claro que a implementação deve reutilizar tudo que já existe no `globals.css` sincronizado. Esse direcionamento reduz ambiguidade e força a IA a trabalhar sobre a base de tokens já consolidada, em vez de inventar novas classes ou estilos.

### Validação de variantes, tamanhos e estados
O ajuste do botão não se limita à cor principal: ele precisa refletir a matriz real do componente no Figma, incluindo variantes como `destructive`, `link` e `outline`, além de múltiplos `sizes` e estados. Quando a IA lê essa estrutura, ela reorganiza as classes para cobrir o conjunto completo de comportamentos esperados. Isso inclui mapear tokens como `radius-full` e outros valores já definidos no projeto. O resultado esperado é um `Button.tsx` que preserve a base estrutural do shadcn, mas substitua a configuração visual genérica por uma implementação coerente com o design system.

### Preservação da base do shadcn
Adaptar o botão ao design system não exige descartar a arquitetura do componente gerado. Elementos como `asChild` e `Slot` continuam úteis porque sustentam a composição e a flexibilidade do componente. A mudança ocorre na camada de variantes e classes, não na mecânica central do componente. Isso permite aproveitar a ergonomia do shadcn enquanto a aparência e o comportamento passam a obedecer ao design do produto.

### Conflitos entre classes e tailwind-merge
Uma implementação visualmente correta ainda pode falhar por conflitos de merge de classes. O caso de `text-primary-foreground` mostra isso: o `background` do botão ficou correto no modo light, mas o texto não apareceu porque a classe não estava sendo tratada corretamente. O problema não estava no `globals.css`, e sim na forma como o `tailwind-merge` lidava com aquela classe. A correção exigiu ajustar a configuração utilitária para que a classe personalizada fosse reconhecida e preservada no merge.

### Debug orientado por sintoma visual
Quando um componente renderiza parcialmente correto, o sintoma visual indica onde investigar. Se o fundo aparece e o texto some, o token de cor de texto ou sua resolução no pipeline de classes vira o principal suspeito. Esse tipo de debug evita alterar o design system sem necessidade e concentra a correção na infraestrutura de composição de classes. Em vez de mexer nos tokens sincronizados, a solução foi adaptar o utilitário responsável pela fusão das classes.

### Verificação em light e dark mode
Depois da adaptação, o botão precisa ser validado nos dois temas para confirmar que os tokens semânticos continuam funcionando como esperado. A checagem prática inclui limpar artefatos de build e cache quando o comportamento visual não corresponde ao estado atual do código. Isso evita diagnosticar como erro de tema algo que na verdade é resíduo de compilação do Next.js. A validação final deve confirmar consistência de cor, contraste e comportamento de `hover` em ambos os modos.

### Composição com CVA e herança de hover
O uso de `CVA` continua valioso porque organiza variantes e permite combinar classes base com sobrescritas específicas. Um `hover` definido em uma camada mais alta pode incidir sobre várias variantes, e cada uma delas pode sobrescrever esse comportamento quando necessário. Essa composição reduz duplicação e mantém o botão extensível sem perder controle sobre o design. Quando a estrutura está correta, o componente deixa de ser apenas funcional e passa a ser uma peça reutilizável do design system do projeto.

## Transcrição

**[00:00]** Nesta aula, nós vamos fazer as adaptações no botão, uma vez que nós já fizemos a correção na última aula do global CSS, está sincronizado com o Figma, temos o nosso arquivo de auditoria, em Items aqui não tem nada, as mudanças que ele fez em Figma Styles, apenas por questão de alinhamento, não temos nenhum problema. Nós podemos até rodar aqui o Figma Apply. Tokens Tailwind versão 4, que ele não vai fazer nenhuma mudança. Não temos nada a aplicar. Na questão do Scale Gaps, tudo ok, nada a aplicar.

**[00:50]** Então, vamos colocar aqui um new. Uma vez que nós temos esses componentes sendo criados pelo ChatCenter, nós já vimos que ele vai combinar essas classes do Tailwind, que ele já tem um modelo de trabalho. Mas isso não significa que o nosso botão vai ficar já no ponto para ser utilizado. Vamos pegar aqui o pgTestX e na verdade já temos aqui o botão. Depois de fazer todas essas mudanças, será que o nosso botão está ok? Já está. Pelo menos as cores vão estar ok. A cor está correta.

**[01:48]** Mas podemos ter essas fricções. Nós não temos certeza se essas classes estão ok. Podemos ter variantes que estão definidas lá no Figma que não estão definidas aqui. Ou outras propriedades também que estão definidas lá que não estão definidas aqui. Então entra aquilo que nós já conversamos sobre o implement design do Figma, essa skill. E aí nós podemos passar apenas o botão, ou passa-se o endereço, posso pegar aqui do Figma, a gente vai aqui na parte de componentes e pega aqui a hierarquia dos botões, pode até se pegar aqui, seleciono já tudo, aí aqui em cima muda o endereço, aí eu quero implementar, e aí eu posso ainda... ser mais categórico, dizendo que use tudo já existente no globals.css, que já está sincronizado com o Figma.

**[03:07]** Você vai escolher a forma de trabalhar de acordo com o seu modelo que você está utilizando. A questão é que nós já vimos que isso aqui utiliza muito token, então... tem muitas pessoas que fazem componente por componente, ou pedaços da página, pedaços, ou uma página inteira, você que vai fazer essa adaptação, mas independente disso estar ali no nosso workflow, posso colocar uma parte ali para que ele faça essa auditoria dos componentes e faça a implementação, ou faça sozinho, você vai ter que fazer isso de qualquer forma. Nós precisamos fazer essa sincronização, pelo menos a primeira vez. para que ele faça essas adaptações. Então, com esse Implement Design e isso tudo aqui, Na verdade, eu fiz errado, porque eu não falei para ele que a culpa é minha.

**[03:59]** Use tudo que já é existente no Global CSS, use tudo já existente no Global CSS, que já está sincronizado, que já está sincronizado, para implementar o button, que está em Button.tsx. Por enquanto nós não temos ainda uma referência de design, então é importante colocar essas informações, porque ele vai procurar o componente Button que nós selecionamos, na verdade é esse endereço, e vai ligar com esse Button.tsx aqui. Então, esse aqui é o prompt correto. Aquele outro lá estava genérico, ela poderia sair implementando outras coisas, apesar de estar selecionado o botão. A gente nunca sabe.

**[04:48]** como as coisas vão acontecer se o nosso prompt não está mais direto. Então, vamos aguardar aqui a implementação do botão. Nós já podemos ver que ele está verificando as variantes. Então, tem a variante destrutiva, tem a variante de link. Aqui em cima, quais variantes são existentes. E aí, para cada variante tem as... definições de propriedades, ele vai fazer mudanças, com certeza, pode manter boa parte dessas classes, mas ele vai ter que fazer as mudanças para deixar sincronizado com o que está no Figma. Olha só, ele já está fazendo aqui muitas mudanças. Aqui em cima ele mostrou que ele tem um contexto para implementar.

**[05:37]** No Figma temos seis variantes, três sizes e seis estados. Os sizes vão usar esses tokens. Então até mesmo esse Radius Full é exatamente por conta que nós colocamos algo aqui já no Globals e ele está utilizando como referência. Temos esse 999, que foi o que eu defini. Ele tem o Primary, Fireground, Secondary, Destrutivo, Link, enfim, então ele foi saindo com várias mudanças. Vamos colocar aqui lado a lado. Veja só a diferença do que tinha... Na verdade, isso aqui ficou um pouco ruim.

**[06:25]** Agora sim. Antes tinha até essa âncora com hover. Então, ele antes estava dizendo que o default era para ser uma âncora. Ele tinha que ter... Se fosse uma âncora, tem um hover pegando o background primary, a cor definida com o background primária, em 80%. para ter a diferença quando eu passasse o mouse. Agora nós já temos uma diferença. Obviamente aqui não definimos algo para hover, poderíamos definir. Isso seria uma melhoria no design, mas ele fez as adaptações. Link não tinha, se eu não me engano, ele acabou adicionando. O size também ele saiu modificando.

**[07:19]** Tem algumas classes de Tailwind que são mais difíceis de entender. Nós temos uma sintaxe complexa que pode ser definida. Eu acredito que ele já tenha terminado aqui a implementação. Ficou totalmente quebrado por conta do meu scroll. Então, vamos sair e entrar novamente. Então, seis variantes, três tamanhos. Preservado as questões aqui do chatCN, que é o asChild, o slot, que são a base aqui do componente. Isso ele não mudou.

**[08:06]** Então, vamos fazer aqui... Ah, já estava rodando, achei que não. Vamos dar uma olhada em como vai ficar aqui o botão. E o que aconteceu com o texto? Vamos colocar aqui color. Ele ficou com o texto em branco. Ele fez aqui uma série de mudanças. O text primary foreground. Vamos olhar.

**[09:00]** Obviamente, eu poderia pedir para... que ele fizesse o debug, então eu não tenho, na verdade, essa classe aqui, a princípio eu não tenho. Estou fazendo aqui a pesquisa. Ao renderizar o botão no light, o background ficou correto, mas o texto não apareceu.

**[09:56]** Isto para o button que está no background. page .tsx. Vou colocar aqui o page padrão para ele poder fazer análise. Esse text -primary foreground não existe aqui no global CSS. Ele identificou um problema com o chat -cn quando foi se fazer aqui o merge, o tailwind -merge que foi adicionado por ele. Então... teve um conflito com essa classe. Então, olha só o que ele vai fazer ali. Ele vai dentro do Utils, para o font -sizing, ele vai colocar essa lista e agora nós vamos conseguir usar a classe.

**[10:55]** Então, vamos vir para cá. Então, está aqui o nosso botão e a forma como nós criamos esse botão foi... Vou tirar esses outros arquivos aqui que não estão sendo utilizados. Na verdade, até o botão, eu não quero ele, eu só quero o pgtsx, ele está como o large. Vamos colocar aqui um botão padrão, que vai ser esse botão, não esse aqui, porque nós estamos no modo light. Olha só, esse aqui é o botão básico, porque essa primeira variação dele é esse botão aqui.

**[11:50]** Ficou idêntico. E aí se eu mudar para Outline, variante Outline, ele vai inverter, ficando com o contorno branco e a fonte também branca. Ele tem um pequeno hover, não sei se está dando para você poder ver no vídeo, quando eu passo o mouse, um pouquinho de brilho é adicionado nele. Então nós precisamos fazer essas configurações e ainda Combinar ou consertar alguns problemas em como nós estamos fazendo o nosso design. Ele teve que fazer algumas mudanças em relação ao Tailwind.

**[12:39]** Merge e não foi nada no globals.css. Eu vou desativar aqui o dark, então eu vou excluir o compilado do Next porque vai estar com caching. Agora vamos atualizar aqui. E ele ainda está com o dark, não era para ele estar com o dark, porque não tem nem mais dark aqui. O problema é que essa página também, o login é melhor.

**[13:29]** Só que esse botão do login, eu acredito que não seja o botão. A gente pode cortar o button e aí tira. Deixa o botão padrão. Aí, pronto. Temos o nosso sign-in aqui. E aí se eu quiser voltar aqui novamente. Pronto. Aí rodamos.

**[14:15]** Só para ver a página de login estilizada. Aqui está o nosso botão. Então ele está funcionando de ambos os modos. Já está com o hover adicionado. O default não tem hover, mas deve ter alguma configuração que já está permitindo isso aqui. Porque ele vai fazer sempre o join. Então deixa eu ver se tem um hover. Aqui em cima já tem um hover padrão aqui em cima. Vai acabar incidindo em todos os outros e eles podem sobrescrever se quiser. Por isso que é bom esse CVA para poder combinar com tudo que nós temos. Nós já temos agora um botão de respeito com todo o nosso design.

**[15:10]** Então finalizamos essa parte aqui, agora nós já podemos construir os nossos componentes se a gente quiser.

---

← [Sincronizando globals.css com o Figma](../m09-projeto-pratico-workflow-base-design/fc08-m09-a18-sincronizando-globals-css-com-o-figma.md) · [Criando regras do design system](../m09-projeto-pratico-workflow-base-design/fc08-m09-a20-criando-regras-do-design-system.md) →
