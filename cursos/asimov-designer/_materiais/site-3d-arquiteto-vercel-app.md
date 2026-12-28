# Materiais: Criando Sites Imersivos em 3D

Fonte: <https://3d-arquiteto.vercel.app/material>

Módulo 1 · Aula 2

# Estratégia de hidratação no Astro

Prompt para analisar os componentes React importados no projeto e aplicar a diretiva de hidratação ideal (client:load, client:idle, client:visible ou client:only) conforme a posição de cada um na página.Astro & React

## Estratégia de hidratação

Prompt para analisar o projeto e definir a melhor estratégia de hidratação nos componentes React importados conforme a sua posição na página.

1. 

  Prompt de código

#### Hidratação ideal dos componentes

  Analisa os componentes React importados e aplica a melhor diretiva de cliente (client:load, client:idle, client:visible, client:only) para cada caso.

  

  

  Prompt 01

  

```
Atue como especialista em Astro e React. Analise o projeto e aplique a estratégia de hidratação ideal nos componentes React importados, conforme a posição de cada um na página:
```

Módulo 2 · Aula 1

# Métodos de animação, Timeline & Easing

Prompts para demonstrar from(), to() e fromTo(), agrupar os movimentos numa gsap.timeline() e refinar a física do card com easings, stagger e ajuste fino de ritmo.GSAP

## Movimentando o card

Dois prompts: o primeiro apresenta os métodos e a timeline; o segundo refina a física e a hierarquia do movimento.

1. 

  Prompt de código

#### from(), to(), fromTo() & Timeline

  Diferença prática entre os métodos, agrupamento numa gsap.timeline() e encadeamento com position parameter ("-=0.3", "<").

  

  

  Prompt 01

  

```
Por favor, crie um código de exemplo e me ajude a implementar o seguinte:
    1. Métodos de Animação: Demonstre a movimentação do card usando os métodos from(), to() e fromTo(), destacando a diferença prática entre eles para esse card.
    2. Uso de Timeline: Agrupe essas movimentações em uma gsap.timeline().
    3. Encadeamento e Ritmo: Demonstre como encadear os movimentos em sequência, criando sobreposição de movimentos (overlap) e ajustando o ritmo utilizando o parâmetro de posição (position parameter, ex: "-=0.3", "<").
```

1. 

  Prompt de código

#### Easing, hierarquia e ritmo

  Curvas de easing com personalidade, stagger para guiar a atenção e ajuste fino de duração e intervalos.

  

  

  Prompt 02

  

```
Atue como especialista em UI Animation e GSAP. Preciso refinar a física e a hierarquia de movimento do meu card para torná-lo natural e fluido, sem sobressaltos desnecessários.
Siga estas diretrizes para implementar o código:
    1. Curvas de Easing (Física do Movimento): Aplique easings com personalidade (como power2.out, back.out ou sine.inOut) para dar sensação de peso, aceleração e desaceleração. Mostre a diferença entre um movimento mecânico (linear) e um fluido.
    2. Hierarquia e Foco: Aponte o elemento principal da animação e garanta que os elementos secundários não compitam visualmente. Use micro-delays (stagger) e durações ajustadas para guiar a atenção do usuário.
    3. Ajuste Fino de Ritmo: Crie uma Timeline simples ajustando apenas duração, intervalos (delays/position parameter) e easings antes de adicionar múltiplos efeitos.
Forneça o código GSAP limpo, com comentários explicando a escolha das curvas de easing e como elas alteram a percepção de peso do elemento.
```

Módulo 2 · Aula 2

# ScrollTrigger, Scrub & Pin

Registro do plugin ScrollTrigger, primeiro gatilho com markers e toggleActions, e depois scrub + pin para contar uma história em etapas dentro de uma seção travada.ScrollTrigger

## Animações acionadas por scroll

Do primeiro gatilho com markers até uma seção pinada com scrub contando uma narrativa em etapas.

1. 

  Prompt de código

#### Registro do plugin & primeiro trigger

  trigger, start/end, markers: true e toggleActions para controlar entrada, saída e volta do scroll.

  

  

  Prompt 01

  

```
Atue como especialista em GSAP e animações acionadas por scroll. Preciso registrar o plugin ScrollTrigger e configurar o primeiro gatilho de rolagem para animar um componente.
Por favor, forneça o código completo e explicado cobrindo os seguintes pontos:
    1. Registro do Plugin: Registre o ScrollTrigger no GSAP de forma correta (garantindo compatibilidade com frameworks de renderização/SSR, se aplicável).
    2. Primeiro Trigger Básico: Crie uma animação associada a um card usando a propriedade scrollTrigger, definindo:
    * trigger: o elemento acionador.
    * start e end: a posição exata onde a animação começa e termina no viewport (ex: "top 80%").
    1. Modo de Depuração (Markers): Habilite a opção markers: true para podermos visualizar os gatilhos no navegador e ajustar a precisão do disparo.
    2. Comportamento de Disparo: Mostre como usar a propriedade toggleActions (ex: "play none none reverse") para controlar o que acontece quando o usuário entra, sai ou rola a página de volta.
Traga o código limpo, bem comentado e pronto para ser testado na prática.
```

1. 

  Prompt de código

#### Scrub, pin & narrativa em etapas

  scrub: true vs. scrub: 1, fixação da seção com pin e escopo de scroll com end: "+=1000".

  

  

  Prompt 02

  

```
Crie um exemplo de código e me ajude a estruturar o seguinte:
    1. Conexão com o Scroll (scrub): Vincule o progresso da animação diretamente ao movimento da barra de rolagem (se o usuário desce a página, a animação avança; se sobe, ela retrocede). Demonstre a diferença entre scrub: true e o uso de valores numéricos como scrub: 1 para criar uma resposta mais suave (smooth lag).
    2. Fixação da Tela (pin): Mantenha uma seção (ou contêiner) travada na tela enquanto a sequência de animação ocorre.
    3. Casos de Uso Narrativos: Estruture um cenário de apresentação em etapas (como a revelação gradual de detalhes de um projeto/produto) dentro dessa seção travada.
    4. Configuração de Escopo: Defina os pontos de start e end adequados (ex: end: "+=1000") para dar o espaço necessário de scroll sem tornar a navegação cansativa ou travada além do necessário.
```

Módulo 2 · Aula 3

# Parallax & Reveal ao rolar

Seção com parallax entre fundo e primeiro plano e reveals no scroll, construída só com elementos visuais em CSS (sem imagens).Parallax

## Profundidade com camadas em CSS

Camadas se movendo em velocidades diferentes para deixar o efeito de profundidade e o ritmo visual bem claros.

1. 

  Prompt de código

#### Seção de parallax + reveal

  Cards, formas geométricas e padrões de cor no lugar de fotos, com reveals ao rolar a página.

  

  

  Prompt 01

  

```
Crie uma seção demonstrando um efeito de parallax entre fundo e primeiro plano, além de efeitos de reveal ao rolar a página.
Como não tenho imagens, não use fotos de fundo: crie elementos visuais via CSS (cards, formas geométricas, padrões de cores e camadas) se movimentando em velocidades distintas para deixar o efeito de profundidade e o ritmo visual bem claros e fáceis de entender.
```

Módulo 2 · Aula 4

# Portfólio de Arquitetura com Astro + GSAP

Prompt completo para recriar o site do Studio Marília Rocha: Astro Islands, Lenis, ScrollTrigger, placeholder 3D na primeira dobra e o mapa de reveal, scrub, pin e parallax.Projeto completo

## Studio Marília Rocha

Stack, arquitetura de islands, mapa de seções, mapa GSAP/ScrollTrigger e critérios de aceite — tudo num único prompt.

1. 

  Prompt de código

#### Site de portfólio de arquitetura

  Astro + GSAP 3 + ScrollTrigger + Lenis, usando o design system anexado. Placeholder 3D na primeira dobra (sem Three.js).

  

  

  Prompt 01

  

```
Você é um front-end sênior. Recrie um site de portfólio de arquitetura IDÊNTICO em estrutura, tom e comportamento ao Studio Marília Rocha (Arquitetura & Interiores, Porto Alegre).

STACK OBRIGATÓRIA
- Astro (TypeScript)
- GSAP 3 + ScrollTrigger
- Lenis (smooth scroll) sincronizado com gsap.ticker + ScrollTrigger.update
- Design system: USE O DESIGN SYSTEM QUE EU ANEXEI COMO REFERÊNCIA (tokens, tipografia, layout, components, motion). Não invente outra paleta, tipografia ou linguagem visual. Importe-o e construa as seções só com as classes/tokens dele.
- Sem Three.js / WebGL nesta versão
- Sem cards genéricos no hero; sem estética “AI slop” (sem purple gradient, Inter-only, etc.) — siga o DS anexado

────────────────────────────────────────
ARQUITETURA ASTRO + ISLANDS
────────────────────────────────────────
1) Primeira dobra (above the fold) = Astro Island client-side:
   - Crie um componente island (ex.: FirstFold.tsx ou FirstFold.astro com client:load / client:visible) responsável por:
     a) Placeholder 3D full-viewport (ver abaixo)
     b) HUD mínimo (logo + hint de scroll), se existir no DS
     c) Loader simples opcional
   - Motivo: isolar JS pesado da primeira dobra e hidratar só o necessário.

2) Resto do site = Astro estático (server/build) + um script de motion único (GSAP) carregado de forma otimizada:
   - Preferir client:idle ou import dinâmico depois do first paint
   - Imagens via astro:assets (widths/sizes, lazy abaixo da dobra)
   - Dados em src/data/*.ts (site, works, materials, process, stats, testimonials, studio)
   - Path aliases (@components, @styles, @scripts, @data)

3) Otimização:
   - Sem JS de motion na rota crítica se possível (defer/idle)
   - prefers-reduced-motion: desligar scrub/pin/split/magnetic; deixar conteúdo visível
   - Reveal NÃO deve reverter opacity ao sair por baixo da viewport (toggleActions: "play none none reverse") — senão some tudo no fim da página

────────────────────────────────────────
PRIMEIRA DOBRA — PLACEHOLDER 3D (SEM 3D REAL)
────────────────────────────────────────
Onde hoje haveria walkthrough WebGL, coloque um PLACEHOLDER full-viewport:

- Container fixed/full viewport atrás do conteúdo (z-index baixo)
- Visual: imagem full-bleed OU gradiente + grain do DS + label discreto tipo “Espaço 3D · em breve”
- Altura de scroll da primeira experiência: spacer alto (ex.: ~200–400vh) que serve de “trilho” de scroll ANTES do painel da landing subir
- Ao rolar o spacer: parallax leve no placeholder (translateY / scale scrub) — NÃO câmera 3D
- Depois do spacer, o painel `.landing-content` entra (fundo ink do DS, border-radius topo, sombra) com as seções editoriais

HUD overlay (opcional, se o DS tiver): logo “Studio Marília Rocha”, hint “Role para percorrer”

NÃO implemente canvas WebGL, hotspots 3D, nem loader de GLB nesta versão.

────────────────────────────────────────
MAPA DE SEÇÕES (ORDEM EXATA)
────────────────────────────────────────
Após o spacer / placeholder:

1. HERO
   - Eyebrow: “Arquitetura residencial · desde 2011”
   - Título: “Espaços que permanecem” (permanecem em serif italic do DS)
   - Subtítulo curto sobre luz, materiais e proporções

2. WORKS — Portfólio bento grid
   - Eyebrow “Trabalhos selecionados” + título “Portfólio de residências”
   - Grade 12 colunas:
     · 01 hero alto esquerda (grid-row span 2)
     · 02 wide topo direita
     · 03 fill sob o 02 (mesma coluna)
     · depois square / tall / medium
     · último cinema full-width (aspect ~21/9)
   - Meta sob cada imagem: número + título + cidade/UF
   - Hover: zoom suave na imagem (transform)

3. MATERIALS — “A verdade dos materiais”
   - Lista interativa (Pedra, Carvalho, Concreto, Travertino…) + preview grande
   - Hover/focus troca slide com clip-path diagonal (GSAP timeline curta)
   - Não usar cards; lista editorial com hairlines

4. STUDIO / SOBRE — “Um ateliê de escala humana”
   - Copy + meta (Base / Foco / Desde) | imagem grande
   - PIN + SCRUB (ver mapa GSAP)

5. PROCESS — Método “Como um projeto acontece”
   - 4 etapas: Escuta → Conceito → Detalhamento → Acompanhamento
   - Hairline vertical que cresce com scrub

6. STATS — 4 números (60+, 14, 9, 100%)
   - Contadores com scrub

7. TESTIMONIALS — 2 citações serif italic

8. CONTACT — “Conte sobre o seu lugar”
   - E-mail mailto magnético
   - Cidade + cobertura

9. FOOTER — copyright + tagline

Conteúdo/branding: Studio Marília Rocha | contato@studiomarilia.com.br | Porto Alegre · RS

────────────────────────────────────────
MAPA GSAP / SCROLLTRIGGER (OBRIGATÓRIO)
────────────────────────────────────────
Integração base:
- Registrar ScrollTrigger
- Lenis.on('scroll', ScrollTrigger.update)
- gsap.ticker.add(time => lenis.raf(time * 1000))
- lagSmoothing(0)

A) REVEAL TEXTS (global)
- Classe .reveal-item em eyebrows, títulos de seção, parágrafos, metas, depoimentos, etc.
- from: y: 34, opacity: 0 → to: y: 0, opacity: 1
- ScrollTrigger: start "top 92%", toggleActions "play none none reverse"
- Nunca "play reverse" no onLeave (evita sumir no fim da página)

B) REVEAL IMAGES
- Portfólio: cada .work-image-wrapper inicia com clip-path fechado e ABRE no scroll (scrub ~0.85)
  Alternar máscaras por índice:
  · inset horizontal (cima/baixo/esquerda/direita)
  · polygon diagonal L→R e R→L
- Studio image: clip inset + scale (ver pin)
- Materials preview: clip diagonal no hover (não precisa scrub)

C) SPLIT HEADLINE (Hero)
- “Espaços que” = reveal por palavra (yPercent)
- “permanecem” = reveal letra a letra (stagger)
- Trigger: entrada do título na viewport (play / reverse só no leaveBack)

D) SCRUB (scroll-linked) — ONDE USAR
1. Placeholder 3D (primeira dobra): parallax translateY/scale no spacer
2. Bento images: clip-path open com scrub
3. Process line: scaleY 0→1, transformOrigin top, scrub ~0.5
4. Stats counters: objeto {n:0}→valor com scrub ~0.65, onUpdate escreve número+suffix
5. Studio (mobile <1025): só scrub de clip/scale, SEM pin
6. (Opcional) parallax leve em imagens de Materials/Studio: yPercent scrub suave

E) PIN — ONDE USAR
1. ÚNICO pin principal: seção Studio (desktop ≥1025px)
   - trigger: section
   - pin: container interno
   - end: "+=120%" (ou similar)
   - scrub: ~0.75
   - Durante o pin: imagem de clip inset(12% 18%) → inset(0) + scale 1.18 → 1
   - anticipatePin: 1
   - No mobile: NÃO pin; só scrub curto

NÃO pinne o bento inteiro nem o hero editorial (só o spacer/parallax da primeira dobra).

F) INTERATIVO (GSAP sem scrub)
1. Materials: hover/focus troca slide + clip diagonal
2. Contact: magnetic no e-mail (pointermove puxa x/y leve; leave volta a 0)
3. Work cards: hover scale CSS/GSAP na img (sem conflitar com scrub de clip)

G) PARALLAX — ONDE USAR
1. Primeira dobra / placeholder (obrigatório) — scrub no spacer
2. Imagem do Studio (scale + leve y durante pin/scrub)
3. Opcional: preview de Materials ou cinema do bento com yPercent muito sutil
Manter sutil — site é editorial/luxo, não “efeito demais”.

────────────────────────────────────────
ESTRUTURA DE PASTAS SUGERIDA
────────────────────────────────────────
src/
  components/
    sections/ (Hero, Works, Materials, Studio, Process, Stats, Testimonials, Contact)
    islands/FirstFold (placeholder 3D + spacer + hud)
    WorkCard.astro, SiteFooter.astro, Loader.astro (leve)
  data/ (site, works, materials, studio, process, stats, testimonials)
  layouts/BaseLayout.astro
  pages/index.astro
  scripts/
    smooth-scroll.ts
    reveals.ts
    motion/ (split, bento-clip, materials, studio-pin, process-line, stats-counter, magnetic, index)
  styles/ (importar o design system anexado + site.css mínimo para spacer/placeholder/landing-content)

────────────────────────────────────────
CRITÉRIOS DE ACEITE
────────────────────────────────────────
- Visual e hierarquia fiéis ao DS anexado
- Primeira dobra com placeholder 3D + spacer + parallax scrub (sem Three.js)
- Landing com todas as seções na ordem
- Bento com buraco preenchido (01 | 02/03)
- Pin+scrub só no Studio (desktop)
- Scrub em: placeholder, bento clips, process line, stats
- Reveal texts + reveal images funcionando
- Magnetic email + materials hover
- Astro island na primeira dobra; resto otimizado
- prefers-reduced-motion ok
- Sem sumiço de conteúdo ao chegar no fim da página

Entregue o projeto Astro completo, rodando com npm run dev, com comentários curtos nos pontos de ScrollTrigger (pin/scrub) indicando o “porquê”.
```

Módulo 3 · Aula 1

# Primeiros passos com React Three Fiber

Galeria de geometrias básicas numa island R3F (/exemplos) e um canvas de estudo interativo (/estudo) para entender câmera, luz e material em tempo real.React Three Fiber

## Canvas de exemplos & estudo

Componentes React consumidos como Astro island (client:only="react"), com código comentado para leitura didática.

1. 

  Prompt de código

#### Galeria de geometrias (/exemplos)

  Cubo, esfera, pirâmide, cilindro, toro e cone lado a lado, com chão recebendo sombra, OrbitControls e labels via <Html>.

  

  

  Prompt 01

  

```
Crie um componente React (ex.: src/components/ExemplosCanvas.tsx) que use
React Three Fiber, Three.js e <Canvas> — pensado para ser consumido como
Astro island (não gere HTML/lógica fora do componente; ele precisa ser
"plugável" direto numa página .astro via client:only="react" ou
client:load, sem depender de nada do lado do servidor).

Esse componente vai alimentar a rota /exemplos do projeto Astro (mesma
stack do canvas principal do projeto).

A página deve funcionar como uma "galeria" de formas básicas para o aluno visualizar e
comparar lado a lado.

Requisitos:
1. O componente exporta um <Canvas> do @react-three/fiber como raiz,
   pronto para ser importado e renderizado dentro de uma island Astro
   (client:only="react" ou client:load, seguir o padrão já usado no
   projeto — sem SSR, tudo client-side).
2. Dentro da cena, distribua as seguintes geometrias lado a lado,
   espaçadas no eixo X:
   - Cubo (BoxGeometry)
   - Esfera (SphereGeometry)
   - Pirâmide (ConeGeometry com radialSegments=4, ou TetrahedronGeometry)
   - Cilindro (CylinderGeometry)
   - Toro / donut (TorusGeometry)
   - Cone (ConeGeometry padrão)
3. Cada objeto com cor diferente, usando MeshStandardMaterial.
4. Um plano de chão (PlaneGeometry) recebendo sombra.
5. Ilumine com AmbientLight (baixa intensidade) + DirectionalLight
   posicionada de forma a gerar sombra visível.
6. OrbitControls (@react-three/drei) para o aluno girar a câmera
   livremente.
7. Um label/legenda abaixo ou acima de cada objeto com o nome da
   geometria (pode usar <Html> do @react-three/drei).
8. Comente o código explicando o papel de cada parte (geometria,
   material, luz, câmera) — o código vai ser lido pelos alunos como
   material didático.
9. Estruture o componente pensando em performance de island: nada de
   lógica pesada fora do Canvas, sem re-renders desnecessários, e sem
   nenhuma dependência que exija Node/SSR em runtime.

Stack: Astro + React Three Fiber + Three.js + @react-three/drei.
```

1. 

  Prompt de código

#### Estudo de câmera, luz e material (/estudo)

  Modo câmera na tecla "C", painel de luz, seletor de material e botões "Copiar prompt" gerados a partir do state.

  

  

  Prompt 02

  

```
Crie uma nova página/configurar no projeto Astro (island React + React Three
Fiber) para um canvas de estudo interativo sobre Câmera, Luz e Material.
É material didático: o aluno precisa mexer nos valores e ENTENDER o efeito
de cada um em tempo real.

1. MODO CÂMERA (tecla "C")
   - Ao pressionar "C", ativa um "modo câmera" que permite mover a câmera
     manualmente pelo teclado:
     - cima / baixo
     - esquerda / direita
     - frente / trás (dolly, equivalente a zoom in/out)
   - Use as setas do teclado para os movimentos principais e algumas letras
     de apoio (ex.: Q/E para subir/descer, W/S para frente/trás, A/D para
     lateral) — organize do jeito mais intuitivo, mas mostre sempre na tela
     um pequeno HUD com as teclas ativas e o que cada uma faz.
   - Enquanto o modo câmera estiver ativo, desative o OrbitControls (ou
     sincronize os dois) para não conflitar.

2. PAINEL DE LUZ (HUD/UI)
   - Um painel na tela com todos os controles possíveis da luz principal:
     cor, intensidade (brilho), posição (x, y, z), e — se for
     SpotLight/PointLight — distance, decay, angle e penumbra também.
   - Se fizer sentido, permita trocar o tipo de luz (Ambient, Directional,
     Point, Spot) por um seletor.
   - Pode usar `leva` (@react-three/drei / leva) para gerar os controles
     rapidamente, desde que dê pra ler os valores atuais em código (useControls).

3. SELETOR DE MATERIAL
   - Um seletor na tela (dropdown ou botões) para trocar o material do
     objeto em tempo real entre: MeshStandardMaterial, MeshBasicMaterial,
     MeshPhongMaterial, MeshPhysicalMaterial, MeshToonMaterial, e um toggle
     de wireframe.
   - Para o MeshStandardMaterial/MeshPhysicalMaterial, inclua sliders de
     roughness e metalness.

4. BOTÕES "COPIAR PROMPT"
   - Ao lado do painel de câmera, um botão "Copiar prompt" que copia para
     o clipboard um texto pronto pedindo pra IA aplicar a posição/rotação
     atual da câmera como novo valor inicial no código. Exemplo de formato
     a gerar (usando os valores reais capturados no state):
     "Ajuste o código para usar a câmera com position=[x, y, z] e
     target=[x, y, z] como valores iniciais da cena."
   - Um botão equivalente no painel de luz, gerando um prompt com os
     valores atuais de tipo, cor, intensidade, posição e demais parâmetros
     da luz, pedindo pra IA aplicar esses valores como padrão no código.
   - Os dois botões devem montar o texto dinamicamente a partir do state
     atual (não um texto fixo) e usar navigator.clipboard.writeText.

Stack: Astro + React Three Fiber + @react-three/drei + leva (opcional, para
os sliders) — comente o código para fins didáticos.
```

Módulo 3 · Aula 3

# Modelo GLB, keyframes de câmera & otimização

Importar o GLB da casa na hero, capturar posições de câmera para o scroll-scrub, auditar texturas, comprimir com Draco e trocar o laser beam por um lápis 3D.Modelo 3D

## A casa na hero

Sequência de prompts para trazer o appartement.glb para a hero, preparar os keyframes de câmera e otimizar o modelo.

1. 

  Prompt de código

#### Importar o GLB com useGLTF

  Adiciona o modelo à cena sem ajustes e expõe no console escala, posição, rotação e nome de cada mesh.

  

  

  Prompt 01

  

```
Na página / (hero), importe o modelo GLB de interior da casa usando useGLTF
do @react-three/drei, dentro do componente da island React Three Fiber já
existente. Adicione à cena, sem ajustes ainda. Exponha no console: escala,
posição, rotação e nome de cada parte (mesh) do modelo.

@appartement.glb coloque na hero
```

1. 

  Prompt de código

#### Capturar posições de câmera

  Modo de ajuste manual; cada [espaço] salva position, target e fov num array que vira os keyframes do scroll-scrub.

  

  

  Prompt 02

  

```
Na hero (island R3F, modelo da casa), crie um modo de ajuste manual de
câmera: controles livres (OrbitControls ou equivalente) pra eu mover
posição, ângulo/rotação e zoom (fov ou distância) da câmera enquanto olho
a cena.

Ao pressionar [espaço], salve o estado atual da câmera (position, target/
rotation, zoom ou fov) num array que começa vazio — cada tecla adiciona um
novo item ao array, sem sobrescrever os anteriores.

Mostre na tela (HUD simples) quantas posições já foram salvas e, no
console, o array completo a cada nova captura, já formatado como JSON
pronto pra copiar. Esse array vai virar os keyframes de câmera do scroll-
scrub da próxima aula.
```

1. 

  Prompt de código

#### Auditoria de texturas e materiais

  Lista nome, resolução e formato de cada textura e sugere reduções para o espaço que ocupam na tela.

  

  

  Prompt 03

  

```
Liste todas as texturas e materiais usados no modelo GLB da casa (nome, resolução, formato). Aponte quais texturas são grandes demais pro espaço que ocupam na tela da hero e sugira redução de resolução/formato para cada uma.
appartement.glb
```

1. 

  Prompt de código

#### Compressão Draco

  Configura o DRACOLoader no useGLTF, gera a versão comprimida e compara o tamanho antes e depois.

  

  

  Prompt 04

  

```
Aplique compressão Draco no modelo GLB da casa usado na hero. Configure o DRACOLoader no useGLTF e gere a versão comprimida. Ao final, mostre o tamanho do arquivo antes e depois.
```

1. 

  Prompt de código

#### Lápis 3D no lugar do laser beam

  Substitui a bolinha que acompanha o scroll ao lado dos cards por um lápis vertical (lapis.glb).

  

  

  Prompt 05

  

```
Na página /, substitua a bolinha do laser beam (que hoje acompanha o scroll ao lado dos cards) por um modelo 3D de lápis, na vertical.
Importe o GLB do lápis com useGLTF, dentro da mesma island R3F da hero.
O lápis deve descer verticalmente acompanhando a posição de scroll, alinhado aos cards, no lugar exato onde a bolinha aparecia.
lapis.glb
```

Em Breve

# Conteúdo da Aula

O material desta aula estará disponível em breve. Utilize o menu do topo para navegar entre as aulas já publicadas.
