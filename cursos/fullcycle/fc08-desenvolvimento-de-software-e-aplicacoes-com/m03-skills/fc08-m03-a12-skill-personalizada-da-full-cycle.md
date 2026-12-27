---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Skills"
aula: 12
titulo: "Skill Personalizada da Full Cycle"
duracao: "08:18"
status: transcrita
conteudo_id: 17531
video_id: "0be3ccdb-9ac5-4ff1-aa8d-f6c79da30e56"
temas: []
---

# Skill Personalizada da Full Cycle

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Skills](fc08-m03-skills.md)

← [Criando servidor MCP com Skill](../m03-skills/fc08-m03-a11-criando-servidor-mcp-com-skill.md) · [Página gerada com a Skill da Full Cycle](../m03-skills/fc08-m03-a13-pagina-gerada-com-a-skill-da-full-cycle.md) →

## Resumo da plataforma

### Skill de Design System para contexto corporativo
Uma skill personalizada de design system encapsula as regras visuais de um produto para que a IA consiga gerar interfaces consistentes com a identidade da empresa. Retomando a separação entre `skill.md` e referências, o valor aqui não está em repetir instruções genéricas de front-end, mas em concentrar o conhecimento específico da plataforma: branding, tokens, componentes, layouts e variações reais de tela. Isso reduz ambiguidade na geração de UI e evita que a IA produza soluções visualmente corretas apenas em termos técnicos, mas desalinhadas com o produto.

### Front matter como mecanismo de descoberta da skill
O front matter continua sendo a camada que “vende” a skill para a IA, mas aqui ele é aplicado a um caso interno de design system. A descrição informa que a skill cobre tokens, cores, tipografia, espaçamento, bordas, componentes, padrões e layouts, além de deixar explícito quando ela deve ser usada: criação de interfaces, revisão visual e implementação de páginas da área do aluno. As keywords ampliam a chance de ativação em pedidos relacionados a layout, componentes, tema escuro e student area, o que torna a skill mais fácil de ser acionada no momento certo.

### `skill.md` como resumo operacional da identidade visual
O arquivo principal funciona como um mapa de navegação da identidade visual da plataforma. Em vez de carregar todos os detalhes de uma vez, ele resume os elementos centrais: tema dark-first, posicionamento da marca, tom visual e acesso a ativos como o logo em SVG. Esse resumo dá contexto suficiente para a IA começar a trabalhar e, quando necessário, aprofundar a consulta nas referências especializadas.

### Design tokens e regras visuais como base de consistência
Os design tokens registram decisões reutilizáveis de interface, como cores, fundos, tipografia, espaçamento, bordas e estados visuais. Aqui eles aparecem acompanhados de tabelas e anotações de uso, o que é crucial porque um valor isolado de cor ou fonte não explica onde aquele token deve ser aplicado. Quando a IA recebe não só o token, mas também a intenção de uso — por exemplo, inputs, cards ou áreas específicas da interface — ela consegue produzir telas mais consistentes e com menos retrabalho.

### Regras gerais para decisão rápida
As 16 regras gerais cumprem o papel de checklist resumido para decisões frequentes de implementação. Isso é útil porque nem toda tarefa exige abrir documentação extensa; muitas vezes a IA só precisa de um conjunto curto de critérios para escolher corretamente um padrão visual. Quando o problema exige mais precisão, essas regras apontam para as referências detalhadas, preservando a estratégia de carregamento sob demanda já estabelecida anteriormente.

### Referências visuais e ativos anexados
As referências visuais complementam o texto com screenshots, SVGs e outros artefatos que representam a interface real. Em design system aplicado a IA, isso importa porque muitos padrões visuais são mais fáceis de reconhecer por comparação do que por descrição textual. O uso de imagens como referência transforma a skill em um pacote multimodal de orientação, especialmente útil para páginas com forte dependência de composição visual.

### Integração com Figma via MCP
Os IDs e nodes do Figma conectam a skill a uma fonte viva de verdade visual. Quando existe um servidor MCP do Figma, a IA pode consultar diretamente os elementos do design, recuperar detalhes e alinhar a implementação ao arquivo original, aproximando o resultado de um front-end pixel perfect. A skill, nesse caso, não substitui o Figma; ela organiza quando e como esse acesso deve ser usado dentro do fluxo de geração.

### Referências por página e por componente
A estrutura de referências separa o conhecimento em duas dimensões: páginas e componentes. Nas páginas, entram base layout, login, cursos, módulos, trilhas, lições, home e progresso, cada uma com sua origem no Figma e uma visão próxima de mockup; nos componentes, entram botões, bordas, cards e suas variações. Essa divisão ajuda a IA a decidir se o problema atual é de composição de tela inteira ou de implementação detalhada de um elemento isolado.

### Variações de layout fora do padrão principal
Nem toda interface segue o layout base, e a skill precisa capturar essas exceções explicitamente. Páginas de documento, modals, login e visualização de vídeo em tela cheia exigem regras próprias, porque reutilizar cegamente o padrão dominante gera interfaces incorretas. Registrar variações evita que a IA trate exceções como inconsistências e melhora a aderência em cenários reais de produto.

### Estratégia de organização: resumo no `skill.md`, profundidade nas referências
A organização final combina um núcleo curto no `skill.md` com documentação aprofundada em arquivos de referência, imagens e ponteiros para o Figma. Essa estrutura mantém a skill acionável sem inflar contexto desnecessariamente, ao mesmo tempo em que preserva acesso a detalhes quando a tarefa exige precisão maior. Em um ambiente corporativo, isso transforma o design system em uma skill reutilizável para criação, revisão e evolução de interfaces da plataforma.

## Transcrição

**[00:01]** Bom, pessoal, ainda falando, obviamente, sobre Skills, eu quero mostrar um outro exemplo prático, mas de uma situação nossa aqui da FullCycle. Aqui na FullCycle, a gente tem uma plataforma do aluno e essa plataforma, provavelmente, onde você deve estar assistindo esse vídeo, ela tem, assim, várias regras de design. Então, você tem cores, botões, padrões, sombra, logo e todos esses tipos de coisa que ainda a área de front-end está muito acostumado com design system, tem um guia muito bem organizado para você sair conseguindo criar as coisas de uma forma mais simples, né? Hoje em dia a gente usa, inclusive, Figma aqui, você consegue conectar com o servidor MCP do Figma para conseguir trazer as cores, fazer com que a IA consiga fazer o front-end quase que pixel perfect, etc. Porém, se você tiver uma skill para ajudar nesse processo, tá? Então, isso que eu quero mostrar para vocês, porque é uma skill personalizada que tem aqui para a empresa. Então, o que isso significa? Deixa eu abrir aqui por enquanto, aqui somente para você dar uma olhada. Aqui é o front matter, e aqui está a descrição, que é a forma de a gente vender a nossa skill para a IA, né? Então, fala, ó, um design system, visual guidelines para full cycle learning, Platform provides tokens, colors, typography, spacing, borders, componentes, patterns and page layouts, framework, agnostic. Você vai usar quando? Criar ou modificar interfaces para Full Cycle, Student Area, implementar novos componentes ou páginas de front-end com qualquer stack de front-end, revisar o front-end para consistência visual, criar screens

**[01:54]** telas ali como cursos, listagem de cursos, módulos, lições, acessos do estudante, parte de finanças, certificados, etc. E ainda você pode colocar algumas keywords, que toda vez que você cita essas keywords, também ela consegue chamar um pouco mais a atenção da IA. Então, uma dica também para a Front Matter é essa parte de keywords. Ou seja, System, Component, Layout, Dark Team, Student Area, aqui. Então, esse aqui, galera, é o nosso Front Matter. Ou seja, é a forma de a gente vender isso pra IA. Agora, aqui... as coisas começam a mudar um pouco. Deixa eu mudar aqui para o nível de visualização, para a gente conseguir ver um pouco melhor. Então, aqui ele traz a Current Platform, aqui o tema é Dark First, mas o ponto importante aqui é identidade, aqui Branding, tem a parte A marca FullCycle, o tom é profissional, moderno, tech-oriented, e aqui já tem o logo da FullCycle em SVG. Então, se você olhar aqui, aqui é a pasta onde está a nossa Skill, eu tenho aqui Assets, SVGs, e aqui eu tenho o logo FullCycle, que é o nosso logo aqui que está em SVG.

**[03:21]** Então, a gente já traz o logo. E agora, aqui as coisas começam a ir mais longe. Design tokens, colors, background, valor, utilização, main page, background. E aqui vai indo longe. Aí é cor pra caramba, galera. Deixa eu ver até se não fica melhor dessa forma com o markdown. Não, não fica melhor com o markdown. Tem um visualizador de markdown que é melhor ver dessa forma, mas tudo bem. Tabelas de cores, anotações, olha, esse cara normalmente é sistematicamente utilizado para inputs, né, VPUs... cards de subcategorias, etc, etc. Então, aqui tem notas importantes sobre a marca, sobre os textos, as descrições, os tipos de borda, os status, aqui, typography, aqui ele vai longe, a fonte primária, fonte secundária, a escala que é utilizada, os pesos em relação à linguagem, em relação às linguagens, em relação às partes que vão ser mostradas no site, espaçamento, borda, componentes, e aí tem os principais componentes, onde tem botão de submit, secundário, de filtro, ghost... Cara, basicamente tem tudo quanto é componente que a gente colocou. Layout das páginas, né? Depois a gente vai pra lá. Regras gerais. Então, eu tenho aqui 16 regras, baseado onde ele pode olhar pra ter um resumo Fácil na hora que ele precisa resolver algum problema, mas se ele precisar detalhar mais, ele vai entrar nas referências, tá? E aqui tem embaixo, referências visuais. Então, tenho algumas partes, screenshots que a gente tem, algumas que tem do Figma, alguns que eu tirei e tenho ali na plataforma.

**[05:11]** E aqui tem os nodes do Figma, caso você tenha um servidor MCP. Então, a IA pode usar um servidor MCP do Figma para acessar e conseguir também fazer consultas ali. E aqui, SVGs. Então, se você perceber, com essa página já fica muito mais fácil para ele conseguir ter uma ideia de como funciona a nossa identidade visual. Por outro lado, olha só que interessante, aqui eu tenho referências, e aqui, referências é páginas, e aqui a parada vai longe, porque agora já são conteúdos mais específicos. Então, base layout, login, meu curso, os módulos, as trilhas, as lições, a home do portal, o progresso. Então, para cada parte, ele dá uma ideia de como é que funciona meio que um mockup ali do projeto e ele sempre coloca qual é a referência e de onde esse cara veio do Figma. As trilhas, as lições, os contextos e etc, aí ele dá uma visão das páginas. Agora a gente tem variações de páginas também que não seguem necessariamente sempre o mesmo padrão, né, então são desde páginas de documento, modals, a parte de login não segue o mesmo padrão, quando vai ver o vídeo em full size também não segue, então assim, tem diversas, tem de várias variações, né, é isso que eu queria falar, não queria ser redundante, e a parte de componentes E daí cada componente eu tenho agora detalhe de tudo. Botão, secundário, borda, cards... Galera, é todas as cores possíveis que você puder imaginar, ele traz aqui pra gente. Ou seja, é um guia completo de como que você pode trabalhar aqui

**[07:05]** para criar os designs e etc. aqui da FullCycle. Então, essa é a ideia. Outra coisa interessante é screenshots, tá vendo? Então, se eu colocar aqui, eu tenho tela de login, student card, documentos, portal home. Então, aqui tem diversas páginas que são usadas como a base pra IA, caso ela queira, ela pode logar e acessar e tudo mais, tá? Então, essa aqui é a ideia principal. Então, eu coloquei um resumo principal aqui no meu skill.md, e as coisas mais aprofundadas como referência. E, nesse caso, eu também coloquei as imagens como referência e também passei a IDs do Figma, caso ele tenha um MCP Server e ele precise consultar ou querer fazer qualquer coisa desse tipo. E aí, com isso, a gente tem aí o nosso, vamos dizer, Skill de Design System da plataforma. No próximo vídeo, eu vou mostrar, a gente vai fazer alguns testes aqui para a gente ver.

---

← [Criando servidor MCP com Skill](../m03-skills/fc08-m03-a11-criando-servidor-mcp-com-skill.md) · [Página gerada com a Skill da Full Cycle](../m03-skills/fc08-m03-a13-pagina-gerada-com-a-skill-da-full-cycle.md) →
