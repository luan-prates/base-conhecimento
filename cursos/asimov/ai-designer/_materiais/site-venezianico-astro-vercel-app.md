# Materiais: Site do relógio Venezianico com Astro (projeto)

Fonte: <https://venezianico-astro.vercel.app/material>

Materiais · Aula 1

# Materiais do projeto

O material foi organizado nas Aulas 2 a 6 — use o menu no topo para navegar.

[Baixar arquivos do projeto](https://drive.google.com/file/d/1qtkfqKQnTgsgsCjb7puiwQGNGXLTA4xl/view?usp=sharing)

Materiais · Aula 2

# Parallax & Hero

Prompts das 6 camadas do parallax "Tempo & Natureza" e da imagem de fundo da Hero.Section

## Section 2 — Parallax Tempo & Natureza

Segunda section: #artesanal / .parallax-section. Prompts de imagem das 6 camadas e prompt de build, em blocos separados.

![Preview — parallax](https://venezianico-astro.vercel.app/material/sections/parallax.png)Preview da section

### Prompt base (imagens)

1. 

  Prompt de foto

#### Instrução obrigatória · todas as camadas

  Bloco comum no início de cada prompt de camada. Já vai embutido ao copiar os prompts abaixo.

  

  

  Prompt de foto

  

```
Instrução obrigatória: preserve exatamente a composição original da imagem, sem alterar layout, enquadramento, proporção, perspectiva, recorte, escala, posição dos elementos ou profundidade. Não mover nada e não criar novos volumes. Altere apenas a aparência visual: materiais, texturas, cores e acabamento da paisagem. O cenário deve parecer um ambiente lunar / extraterrestre, completamente árido e mineral. Não pode existir grama, vegetação, árvores, folhas, musgo ou qualquer elemento terrestre verde. Toda área transparente deve ser preenchida com verde chroma key puro, forte, uniforme, sem gradiente e sem textura.

Após gerar cada camada: remova o chroma key verde e exporte PNG transparente como assets/1.png … assets/6.png (1 = frente / rochas, 6 = fundo / horizonte). No CSS do site as camadas recebem filter grayscale(100%) brightness(0.68) contrast(1.15).
```

### Prompts por camada

1. 

  Prompt de foto

#### Camada 1 — pessoa no topo da rocha

  assets/1.png · p-layer1 (frente)

  

  

  ![Antes — camada 1](https://venezianico-astro.vercel.app/material/imagesPrompts/nature-1.png)Antes→

  ![Depois — camada 1](https://venezianico-astro.vercel.app/material/imagesPrompts/1.png)Depois

  

  Prompt de foto

  

```
[coloque a imagem original aqui] [coloque a imagem de referência aqui]

Instrução obrigatória: preserve exatamente a composição original da imagem, sem alterar layout, enquadramento, proporção, perspectiva, recorte, escala, posição dos elementos ou profundidade. Não mover nada e não criar novos volumes. Altere apenas a aparência visual: materiais, texturas, cores e acabamento da paisagem. O cenário deve parecer um ambiente lunar / extraterrestre, completamente árido e mineral. Não pode existir grama, vegetação, árvores, folhas, musgo ou qualquer elemento terrestre verde. Toda área transparente deve ser preenchida com verde chroma key puro, forte, uniforme, sem gradiente e sem textura.

Edite esta imagem preservando exatamente o mesmo layout, enquadramento, recorte, proporção, posição da montanha e escala dos elementos. Não altere nada na composição. Troque apenas a aparência da cena para que ela se torne um ambiente lunar / extraterrestre. A rocha deve parecer uma formação mineral da Lua, seca, áspera, craterada, empoeirada, sem qualquer traço de vegetação. Não pode haver grama, musgo, mato ou verde sobre as pedras. A superfície deve ter textura de poeira lunar, rocha vulcânica seca, pequenas crateras, erosão dura e material rochoso em tons de cinza, grafite, chumbo e cinza-claro. A pessoa no topo deve ser substituída por um astronauta, mantendo a mesma posição, escala e leitura visual geral. Onde houver transparência, preencher com verde chroma key bem vivo, puro, uniforme e sem textura.

Export final: assets/1.png (p-layer1, z-index 60, foreground). Preserve alpha after chroma-key removal.
```

1. 

  Prompt de foto

#### Camada 2 — rochas em primeiro plano

  assets/2.png · p-layer2

  

  

  ![Antes — camada 2](https://venezianico-astro.vercel.app/material/imagesPrompts/nature-2.png)Antes→

  ![Depois — camada 2](https://venezianico-astro.vercel.app/material/imagesPrompts/2.png)Depois

  

  Prompt de foto

  

```
[coloque a imagem original aqui] [coloque a imagem de referência aqui]

Instrução obrigatória: preserve exatamente a composição original da imagem, sem alterar layout, enquadramento, proporção, perspectiva, recorte, escala, posição dos elementos ou profundidade. Não mover nada e não criar novos volumes. Altere apenas a aparência visual: materiais, texturas, cores e acabamento da paisagem. O cenário deve parecer um ambiente lunar / extraterrestre, completamente árido e mineral. Não pode existir grama, vegetação, árvores, folhas, musgo ou qualquer elemento terrestre verde. Toda área transparente deve ser preenchida com verde chroma key puro, forte, uniforme, sem gradiente e sem textura.

Edite esta imagem sem mudar absolutamente nada da composição original. Preserve o mesmo enquadramento, os mesmos recortes, a mesma profundidade, a mesma posição das montanhas e a mesma escala dos relevos. Apenas transforme a aparência do ambiente em uma paisagem lunar / alienígena. Remova completamente qualquer sinal de vegetação, grama, árvores, arbustos ou solo terrestre. O cenário deve ser 100% árido e mineral, com pedras secas, poeira lunar, crateras sutis, rochas ásperas e relevo geológico extraterrestre. As superfícies devem ser rochosas e frias, com tons de cinza, grafite, cinza escuro, cinza-claro e areia acinzentada. Não usar verde natural em nenhuma parte da paisagem. As áreas transparentes devem ser preenchidas com verde chroma key puro, chapado, uniforme, sem gradiente e sem detalhes.

Export final: assets/2.png (p-layer2, z-index 50). Preserve alpha after chroma-key removal.
```

1. 

  Prompt de foto

#### Camada 3 — formações intermediárias

  assets/3.png · p-layer3

  

  

  ![Antes — camada 3](https://venezianico-astro.vercel.app/material/imagesPrompts/nature-3.png)Antes→

  ![Depois — camada 3](https://venezianico-astro.vercel.app/material/imagesPrompts/3.png)Depois

  

  Prompt de foto

  

```
[coloque a imagem original aqui] [coloque a imagem de referência aqui]

Instrução obrigatória: preserve exatamente a composição original da imagem, sem alterar layout, enquadramento, proporção, perspectiva, recorte, escala, posição dos elementos ou profundidade. Não mover nada e não criar novos volumes. Altere apenas a aparência visual: materiais, texturas, cores e acabamento da paisagem. O cenário deve parecer um ambiente lunar / extraterrestre, completamente árido e mineral. Não pode existir grama, vegetação, árvores, folhas, musgo ou qualquer elemento terrestre verde. Toda área transparente deve ser preenchida com verde chroma key puro, forte, uniforme, sem gradiente e sem textura.

Use esta imagem como base e preserve exatamente a composição original: mesmo recorte, mesmas proporções, mesma perspectiva, mesma profundidade e mesma posição de todos os elementos. Não alterar layout nem silhueta dos relevos. Apenas substitua a aparência da paisagem terrestre por um ambiente lunar / extraterrestre. Toda vegetação deve desaparecer completamente. Não pode haver grama, floresta, árvores, musgo ou qualquer elemento orgânico. O solo e as formações devem parecer feitos de rocha seca, pedra mineral, poeira lunar e superfícies crateradas. As montanhas devem ter aparência dura, árida, áspera e inóspita, com tons de cinza, grafite, chumbo e reflexos frios. O resultado deve lembrar a superfície da Lua, não uma montanha terrestre. Onde houver transparência, preencher com verde chroma key intenso, uniforme, sem gradiente e sem textura.

Export final: assets/3.png (p-layer3, z-index 40). Preserve alpha after chroma-key removal.
```

1. 

  Prompt de foto

#### Camada 4 — faixa larga ao fundo

  assets/4.png · p-layer4

  

  

  ![Antes — camada 4](https://venezianico-astro.vercel.app/material/imagesPrompts/nature-4.png)Antes→

  ![Depois — camada 4](https://venezianico-astro.vercel.app/material/imagesPrompts/4.png)Depois

  

  Prompt de foto

  

```
[coloque a imagem original aqui] [coloque a imagem de referência aqui]

Instrução obrigatória: preserve exatamente a composição original da imagem, sem alterar layout, enquadramento, proporção, perspectiva, recorte, escala, posição dos elementos ou profundidade. Não mover nada e não criar novos volumes. Altere apenas a aparência visual: materiais, texturas, cores e acabamento da paisagem. O cenário deve parecer um ambiente lunar / extraterrestre, completamente árido e mineral. Não pode existir grama, vegetação, árvores, folhas, musgo ou qualquer elemento terrestre verde. Toda área transparente deve ser preenchida com verde chroma key puro, forte, uniforme, sem gradiente e sem textura.

Edite esta imagem preservando rigorosamente o mesmo layout, recorte, enquadramento, posição das montanhas, profundidade e proporção. Não mover nada. Troque somente os materiais, texturas, cores e acabamento do cenário. Transforme a paisagem em um relevo lunar / extraterrestre, completamente árido, sem qualquer sinal de vida. Não pode existir grama, vegetação, floresta, musgo ou áreas verdes naturais. O relevo deve parecer seco, empoeirado, mineral e rochoso, com textura craterada e aparência geológica alienígena. Use tons de cinza, grafite, cinza-pedra, chumbo e variações frias. A iluminação pode continuar coerente com a imagem original, mas o material das montanhas deve parecer lunar. Todas as áreas transparentes devem ser preenchidas com verde chroma key puro, forte e uniforme, sem textura.

Export final: assets/4.png (p-layer4, z-index 30). Preserve alpha after chroma-key removal.
```

1. 

  Prompt de foto

#### Camada 5 — montanhas distantes

  assets/5.png · p-layer5

  

  

  ![Antes — camada 5](https://venezianico-astro.vercel.app/material/imagesPrompts/nature-5.png)Antes→

  ![Depois — camada 5](https://venezianico-astro.vercel.app/material/imagesPrompts/5.png)Depois

  

  Prompt de foto

  

```
[coloque a imagem original aqui] [coloque a imagem de referência aqui]

Instrução obrigatória: preserve exatamente a composição original da imagem, sem alterar layout, enquadramento, proporção, perspectiva, recorte, escala, posição dos elementos ou profundidade. Não mover nada e não criar novos volumes. Altere apenas a aparência visual: materiais, texturas, cores e acabamento da paisagem. O cenário deve parecer um ambiente lunar / extraterrestre, completamente árido e mineral. Não pode existir grama, vegetação, árvores, folhas, musgo ou qualquer elemento terrestre verde. Toda área transparente deve ser preenchida com verde chroma key puro, forte, uniforme, sem gradiente e sem textura.

Transforme esta imagem em uma camada de fundo lunar / extraterrestre, preservando integralmente a composição original. Não altere o recorte, a escala, a posição do horizonte, a perspectiva ou o layout. Apenas mude as texturas, materiais e cores. A montanha distante deve parecer uma formação mineral árida, com aparência seca, rochosa, poeirenta e levemente craterada. Remova completamente qualquer aparência de mata, árvores, vegetação ou grama. O ambiente deve ser totalmente inóspito, semelhante à Lua, com tons de cinza, grafite, cinza-claro, cinza escuro e poeira mineral. Nada de verde natural no relevo. Onde houver transparência, preencher com verde chroma key puro, uniforme, sem gradiente e sem textura.

Export final: assets/5.png (p-layer5, z-index 20). Preserve alpha after chroma-key removal.
```

1. 

  Prompt de foto

#### Camada 6 — horizonte / fundo

  assets/6.png · p-layer6

  

  

  ![Antes — camada 6](https://venezianico-astro.vercel.app/material/imagesPrompts/nature-6.png)Antes→

  ![Depois — camada 6](https://venezianico-astro.vercel.app/material/imagesPrompts/6.png)Depois

  

  Prompt de foto

  

```
[coloque a imagem original aqui] [coloque a imagem de referência aqui]

Instrução obrigatória: preserve exatamente a composição original da imagem, sem alterar layout, enquadramento, proporção, perspectiva, recorte, escala, posição dos elementos ou profundidade. Não mover nada e não criar novos volumes. Altere apenas a aparência visual: materiais, texturas, cores e acabamento da paisagem. O cenário deve parecer um ambiente lunar / extraterrestre, completamente árido e mineral. Não pode existir grama, vegetação, árvores, folhas, musgo ou qualquer elemento terrestre verde. Toda área transparente deve ser preenchida com verde chroma key puro, forte, uniforme, sem gradiente e sem textura.

Edite esta imagem sem mudar absolutamente nada da composição: preserve o mesmo recorte, o mesmo formato da camada, a mesma posição do horizonte e a mesma proporção. Não alterar layout, escala ou perspectiva. Apenas transforme o relevo em um cenário lunar / extraterrestre. A superfície deve parecer mineral, rochosa, árida e desolada, com textura de poeira lunar e formações secas ao fundo. Remova totalmente qualquer leitura de floresta, vegetação, grama ou ambiente terrestre. O resultado precisa parecer um planeta semelhante à Lua, com tons frios e neutros como cinza, grafite, chumbo e poeira clara. Todas as áreas transparentes devem ser preenchidas com um verde chroma key forte, puro, uniforme e sem gradiente.

Export final: assets/6.png (p-layer6, z-index 10, background). Preserve alpha after chroma-key removal.
```

### Prompt de build

1. 

  Prompt de código

#### Build · #artesanal

  Sticky parallax 6 camadas + texto entre as camadas 2 e 1 + algoritmo rAF do main.js.

  

  

  Prompt de código

  

```
Build the PARALLAX LANDSCAPE FOLD (`#artesanal`) exactly like index.html + style.css + main.js.

═══════════════════════════════════════
POSITION
═══════════════════════════════════════
Second fold inside <main>, after #intro, before #hero.
<section class="parallax-section" id="artesanal">

═══════════════════════════════════════
EXACT MARKUP
═══════════════════════════════════════
<section class="parallax-section" id="artesanal">
  <div class="parallax-container">
    <img src="assets/6.png" alt="Céu e Distância" class="parallax-layer layer-6" id="p-layer6" style="z-index:10;">
    <img src="assets/5.png" alt="Montanhas Distantes" class="parallax-layer layer-5" id="p-layer5" style="z-index:20;">
    <img src="assets/4.png" alt="Montanhas Intermediárias" class="parallax-layer layer-4" id="p-layer4" style="z-index:30;">
    <img src="assets/3.png" alt="Montanhas Próximas" class="parallax-layer layer-3" id="p-layer3" style="z-index:40;">
    <img src="assets/2.png" alt="Montanhas em Foco" class="parallax-layer layer-2" id="p-layer2" style="z-index:50;">

    <div class="parallax-text-overlay" id="p-text" style="z-index:55;">
      <div class="parallax-badge">Tradição Murano</div>
      <h2 class="parallax-title">Tempo & Natureza</h2>
      <p class="parallax-description">A aventurina surgiu de forma acidental e mágica no século XVII.
        Redentore traz essa mesma essência: o encontro harmônico entre a tradição dos mestres de Murano
        e a precisão da relojoaria moderna.</p>
    </div>

    <img src="assets/1.png" alt="Rochas de Primeiro Plano" class="parallax-layer layer-1" id="p-layer1" style="z-index:60;">
  </div>
</section>

Layer order (back → front): 6,5,4,3,2, TEXT, 1
IDs p-layer1…p-layer6 and p-text are MANDATORY (main.js).

Assets come from the Image prompts in this section (lunar conversion + chroma key cleanup → transparent PNGs named 1.png…6.png).

═══════════════════════════════════════
CSS (exact)
═══════════════════════════════════════
.parallax-section
- position:relative; height:300vh; background:var(--bg-dark)
- border-top:1px solid var(--border-light); z-index:5
- content-visibility:auto

.parallax-container
- position:sticky; top:0; height:100vh / 100dvh; width:100%; overflow:hidden
- flex center
- ::after fade: absolute bottom 0; height 280px; z-index 65
  background: linear-gradient(to top, #000 0%, transparent 100%); pointer-events:none

.parallax-layer
- position:absolute; bottom:-32%; left:-8%; width:116%; height:160%; max-width:none
- object-fit:cover; object-position:center bottom; pointer-events:none
- filter: grayscale(100%) brightness(0.68) contrast(1.15)
- will-change:transform; transform-style:preserve-3d; backface-visibility:hidden
- NO transform CSS transition (JS drives every frame)

.layer-6 special: top:-8%; bottom:auto; same width/height

.parallax-text-overlay
- absolute; top:50%; left:50%; transform:translate(-50%,-50%)
- flex column center; text-align:center; padding:0 40px; max-width:800px
- opacity:0 initially; transition:none (JS controls opacity/blur/transform)

.parallax-badge → 11px/600/0.25em uppercase lavender; margin-bottom 16px
.parallax-title → EB Garamond clamp(36px,5vw,64px)/500/1.1 white; text-shadow 0 0 40px rgba(0,0,0,.95); mb 24px
.parallax-description → 15px/1.8/300 --text-secondary; max-width 600px; text-shadow 0 4px 15px rgba(0,0,0,.95)

Responsive
- ≤1024: section height 180vh; text overlay top 25%; title mb 16px; desc 14px/1.7
- ≤580: overlay top 20%; padding 0 24px; title 32px

═══════════════════════════════════════
JS PARALLAX (main.js) — exact algorithm
═══════════════════════════════════════
pLayers order array: [p-layer1, p-layer2, p-layer3, p-layer4, p-layer5, p-layer6]
maxOffsets px: [880, 660, 440, 250, 100, 15]  // foreground moves most

On scroll/resize via rAF:
  progress = clamp( -rect.top / (sectionHeight - viewHeight), 0, 1 )
  factor = 1 - progress
  each layer i:
    yTranslate = maxOffsets[i] * factor
    scale = 1 + (0.09 * factor * (6 - i) / 5)
    transform = translate3d(0, yTranslate px, 0) scale(scale)

Text overlay (#p-text):
  textOffset = 240 * factor
  if progress > 0.08:
    t = min(1, (progress - 0.08) / 0.20)
    opacity = t; blur = 12 * (1 - t)
  else opacity 0, blur 12
  transform: translate(-50%, calc(-50% + textOffset px))
  filter: blur(...) or none
  NO fade-out after appearing

═══════════════════════════════════════
ACCEPTANCE
═══════════════════════════════════════
[ ] Sticky 100vh stage inside 300vh scroll track
[ ] 6 layers + text between 2 and 1
[ ] Grayscale/dark filter on layers
[ ] Bottom black fade
[ ] Text “Tradição Murano / Tempo & Natureza” fades in with blur→sharp
[ ] Smooth rAF parallax, no CSS transform transitions fighting JS
```

Section

## Section 3 — Hero

Terceira section: #hero / HeroProduct.astro — hero estática editorial em Astro com fundo único, sem canvas/tilt/overlay e conteúdo alinhado à direita.

![Preview — abaixoParallax](https://venezianico-astro.vercel.app/material/sections/abaixoParallax.png)Preview da section

### Prompts de imagem & build

1. 

  Prompt de imagem

#### Fundo da Hero · girlsWatch

  Gera a foto editorial cinematic 16:9 da mulher com relógio Venezianico para o fundo estático da Hero.

  

  

  ![Referência Master — girlsWatch](https://venezianico-astro.vercel.app/material/imagesPrompts/girlsWatch.png)Referência Master

  ![Auxiliar — girlApple](https://venezianico-astro.vercel.app/material/imagesPrompts/auxiliares/girlApple.jpg)Auxiliar 1 (girlApple)

  ![Auxiliar — Venezianico](https://venezianico-astro.vercel.app/material/imagesPrompts/auxiliares/venezianico.webp)Auxiliar 2 (Venezianico)

  

  Prompt de imagem

  

```
USE THE PROVIDED IMAGE AS THE MASTER REFERENCE AND ABSOLUTE VISUAL SOURCE. THIS IS NOT A LOOSE RECREATION. THIS IS A STRICT VISUAL RECONSTRUCTION TASK. RECREATE THE IMAGE AS IDENTICALLY AS POSSIBLE. DO NOT REDESIGN, REINTERPRET, RESTYLE, MODERNIZE, BEAUTIFY, SIMPLIFY, IMPROVISE, OR INVENT ANYTHING. DO NOT CHANGE THE COMPOSITION, FRAMING, CROP, ASPECT RATIO, LAYOUT, SUBJECT POSITION, CAMERA ANGLE, PERSPECTIVE, DEPTH, LIGHTING DIRECTION, FACIAL VISIBILITY, BODY POSE, ARM POSITIONS, FINGER GESTURE, WARDROBE, JEWELRY, WATCH PLACEMENT, SCALE RELATIONSHIPS, BACKGROUND STRUCTURE, BLUR LEVEL, SHADOWS, HIGHLIGHTS, OR OVERALL CINEMATIC MOOD. THIS MUST LOOK LIKE THE SAME PHOTOGRAPH RECREATED WITH MAXIMUM FIDELITY.

Generate an ultra-realistic cinematic editorial photograph in exact 16:9 horizontal format. The scene is a premium lifestyle / fashion-tech image set in a dark, heavily blurred modern architectural or industrial-looking environment with deep blue-black and charcoal tones. The composition must remain exactly the same: an adult woman occupies mostly the left half and lower-left portion of the frame, while her extended arm, hand and watch occupy the right half. Preserve the large dark negative space in the upper-right and center-right areas. The crop must remain exact, including the top-left cropping of the hair and the lower-left cropping of the torso. Preserve the same visual flow from hair and face edge to collar, sleeve, forearm, watch, and pointing finger.

The subject is an adult woman seen from a three-quarter rear-left angle. Her body is turned away from the camera, with her left shoulder closer to the camera. Her head is turned to the right and slightly downward, looking toward the watch on her extended wrist. Her face must remain only partially visible in side/rear profile. Do not make her face front-facing and do not reveal more of the face than in the reference. Her expression is mostly obscured and her attention is focused on the watch. Her skin tone is warm medium-tan with natural realistic texture and subtle photographic detail.

Her hair is long platinum-blonde / silver, loose, smooth, and slightly wavy, with a subtle side part. Preserve the exact silhouette and flow of the hair, including the way it fills the upper-left side of the frame and is cropped by the top and left borders. The hair must show high-detail strands, with strong warm-white highlights on the lit areas and gray-silver shadow tones elsewhere.

She is wearing an oversized light-blue button-up shirt with very thin dark navy vertical pinstripes. Preserve the exact shirt look: relaxed fit, crisp fabric, visible woven texture, large pointed collar, rolled or pushed-up sleeves, and natural dense folds around the elbow and forearm. The shirt color must remain a cool desaturated blue with navy pinstripes, with bright cool blue-white highlights, medium steel-blue midtones, and deep navy shadows.

She wears a small polished gold hoop earring in the visible ear, and a small metallic piercing detail near the upper ear area. On the wrist/hand in the lower-middle foreground, preserve the thin polished bracelets in warm gold / rose-gold tones, including their delicate minimal design, curved shape, and bright specular reflections.

Her pose and gesture must remain identical. One arm extends almost horizontally from left to right across the lower-middle area of the image. The other hand rises from the lower-middle / lower-center area, closer to the camera, with the index finger extended diagonally upward-right toward the watch. Preserve the exact angle, spacing, and gesture of the pointing finger. Do not alter wrist anatomy, finger count, or hand proportions.

On the extended wrist, preserve the exact position, scale, orientation, and perspective of the analog watch. The watch must remain placed in the right half of the frame, around the lower-right third. It must be a round polished silver metal analog wristwatch with a smooth rounded bezel, slightly domed glossy crystal, ridged crown on the right side, sculpted lugs, and a dark navy / black leather-like strap with a matte to semi-matte finish. The dial must be deep midnight blue with a subtle starry / speckled galaxy-like texture, minimalist and refined, with no numerals, extremely minimal or absent hour markers, a small metallic logo or symbol near the upper dial area, polished silver hour and minute hands, and a very thin central silver seconds hand. The watch must look exactly like the same physical watch from the reference, photographed in the same perspective and light, without changing its proportions, rotation, wrist placement, or scale.

The background must remain a dark, modern, out-of-focus architectural or industrial scene with very low detail due to shallow depth of field. Preserve the overall deep blue-black / charcoal palette and the subtle blurred horizontal structural bands. Preserve the two soft blurred rectangular light shapes toward the middle-right / lower-right background. Do not introduce any new elements, colors, or details. The background must remain strongly defocused and minimal.

The lighting must remain exactly the same: hard directional cinematic light coming from the upper-left / front-left, creating strong warm highlights on the woman’s hair, face edge, forearm, hand, shirt folds, watch case, and jewelry. Shadows must be deep, cool, and high-contrast. Preserve the dramatic warm-vs-cool split, with warm highlights and cool blue-charcoal shadows. Maintain the same premium high-end commercial photographic finish, including restrained saturation, strong contrast, subtle fine grain, realistic hair strands, realistic skin texture, realistic metallic reflections, realistic fabric detail, shallow depth of field, and no CGI appearance.

Technical reconstruction target: exact 16:9 landscape composition, ultra-realistic cinematic editorial photography, natural mild telephoto compression, approximately 70mm full-frame look, shallow depth of field, extremely sharp subject foreground, heavily blurred background, minimal distortion, high-end color grading, cool deep blue-black background, cool blue shirt, warm golden skin highlights, platinum hair with warm highlights, gold jewelry, and overall sophisticated technology-lifestyle campaign aesthetic.

JSON SPECIFICATION TO FOLLOW INSIDE THIS SAME TASK: { "task": "exact_image_reconstruction", "instruction_priority": "maximum_fidelity", "reference_policy": { "use_reference_image": true, "reference_role": "master_reference", "allow_reinterpretation": false, "allow_recomposition": false, "allow_style_change": false, "preserve_exact_layout": true, "preserve_exact_crop": true, "preserve_exact_subject_positions": true, "preserve_exact_camera_angle": true, "preserve_exact_lighting": true, "preserve_exact_depth_of_field": true }, "output": { "aspect_ratio": "16:9", "orientation": "landscape", "style": "ultra-realistic cinematic editorial photography", "quality": "high", "goal": "recreate the same image with no noticeable visual changes" }, "must_preserve": [ "exact 16:9 composition", "exact crop", "exact subject placement", "exact pose", "exact arm direction", "exact finger gesture", "exact watch placement and scale", "exact hair position and silhouette", "exact shirt appearance", "exact dark negative space on the right", "exact background blur structure", "exact lighting direction", "exact cinematic mood" ], "must_not_change": [ "layout", "framing", "camera angle", "perspective", "proportion", "crop", "subject identity", "pose", "watch orientation", "scale relationships", "depth of field", "background composition", "lighting design", "color mood" ] }

NEGATIVE PROMPT: different composition, different framing, different crop, different aspect ratio, centered subject, front-facing portrait, different pose, different arm angle, different hand position, different finger gesture, different watch placement, different watch orientation, smartwatch, different watch design, extra fingers, extra hands, deformed hands, different hair style, different hair color, different shirt color, different shirt stripes, different jewelry, bright background, clean studio background, sharp detailed background, soft flat lighting, weak contrast, illustration, painting, drawing, cartoon, CGI, 3D render, overly retouched skin, beauty retouching, HDR, neon colors, wide-angle distortion.

FINAL RULE: RETURN AN IMAGE THAT MATCHES THE REFERENCE IMAGE AS CLOSELY AS POSSIBLE, WITH NO VISIBLE CHANGES IN COMPOSITION, SCENE DESIGN, SUBJECT PLACEMENT, LIGHTING, OR STYLE.
```

1. 

  Prompt de código

#### Build · #hero

  Hero estática editorial em Astro com fundo único, tipografia sólida e layout alinhado à direita.

  

  

  Prompt de código

  

```````
Build the HERO PRODUCT FOLD (`#hero`) as a clean cinematic Astro section.

The previous interactive galaxy/watch composition must NOT be reproduced.

The new hero must use:

* ONE static background image
* background covering the entire hero
* editorial content positioned on the RIGHT side
* simple typography
* solid text colors
* NO text gradients
* NO overlays
* NO darkening layers
* NO canvas
* NO fake 3D
* NO watch tilt
* NO floating watch image
* NO decorative rings
* NO animated nebula
* NO additional visual effects over the background

The background image itself is the complete visual composition.

═══════════════════════════════════════
TECHNOLOGY
═══════════════════════════════════════

Use Astro.

Implement this fold as a reusable `.astro` component.

Conceptual component name:

`HeroProduct.astro`

Do NOT depend on:

* `index.html`
* `style.css`
* `main.js`
* `galaxy.js`
* React
* Vue
* Three.js
* WebGL
* Canvas
* external animation libraries

Prefer:

* Astro markup
* Astro asset handling
* scoped `<style>`
* minimal or zero JavaScript

No JavaScript is necessary unless required by existing project infrastructure.

═══════════════════════════════════════
POSITION
═══════════════════════════════════════

This is the `#hero` fold.

Conceptual page order:

intro cinematic
→ artesanal/parallax section
→ HERO PRODUCT (`#hero`)
→ marquee
→ subsequent content

Do NOT recreate other sections.

Only implement this hero fold.

═══════════════════════════════════════
CORE VISUAL CONCEPT
═══════════════════════════════════════

The hero must be a full-width cinematic section built around a SINGLE background image.

The background image must occupy the entire hero viewport.

The background image should already contain the intended:

* product
* environment
* lighting
* colors
* shadows
* atmospheric treatment
* composition

HTML and CSS must NOT visually modify the background image.

The background itself is the final artwork.

The textual content sits over the composition on the RIGHT side of the viewport.

The text must be positioned only where the supplied background artwork leaves suitable negative space.

═══════════════════════════════════════
BACKGROUND IMAGE
═══════════════════════════════════════

Use the existing hero background image available in the Astro project.

Do NOT hardcode:

* absolute filesystem paths
* `./...`
* `../...`
* `/assets/...`
* development server URLs
* external image URLs when a local asset exists

Resolve the background image using the existing Astro asset architecture.

Possible strategies:

1. local Astro asset import
2. image source passed as a component prop
3. existing project asset mapping

Use whichever strategy matches the current codebase.

Do NOT force a particular directory structure.

Do NOT duplicate or move the image unnecessarily.

═══════════════════════════════════════
BACKGROUND BEHAVIOR
═══════════════════════════════════════

The image must cover the complete hero.

Required visual behavior:

* full width
* minimum full viewport height
* cover behavior
* centered/carefully positioned crop
* no letterboxing
* no repeated image
* no additional background colors visible while image is loaded, except a neutral fallback if technically required

Conceptually:

```css
.hero-section {
  min-height: 100vh;
  min-height: 100dvh;

  background-size: cover;
  background-repeat: no-repeat;
  background-position: center;
}
```

The exact `background-position` may be adjusted according to the actual artwork so that:

* the primary subject remains visible
* the intended negative space remains available on the right
* text does not cover important parts of the product

═══════════════════════════════════════
NO OVERLAY — CRITICAL
═══════════════════════════════════════

There must be NO overlay between the background image and the text.

Do NOT create:

* `.hero-overlay`
* dark layer
* translucent layer
* color wash
* radial vignette
* linear vignette
* transparent black layer
* blue tint
* purple tint
* gradient layer
* glass layer

Do NOT use:

```css
.hero-section::before
.hero-section::after
```

to darken, tint, blur, recolor, mask, or otherwise modify the background.

Do NOT apply:

```css
filter: brightness(...);
filter: contrast(...);
filter: saturate(...);
filter: blur(...);
opacity: ...;
mix-blend-mode: ...;
backdrop-filter: ...;
```

to the background image.

The original background image must remain visually untouched.

═══════════════════════════════════════
NO BACKGROUND GRADIENT
═══════════════════════════════════════

The previous cosmic radial background must be completely removed.

Do NOT use:

```css
background: radial-gradient(...);
background: linear-gradient(...);
```

as the hero background.

Do NOT combine a gradient with the image.

Do NOT use:

```css
background-image:
  linear-gradient(...),
  url(...);
```

or any equivalent technique.

There must be exactly ONE visual background source:

the supplied hero image.

═══════════════════════════════════════
CONTENT POSITION
═══════════════════════════════════════

All editorial content must be positioned on the RIGHT side of the hero.

Desktop layout concept:

```text
┌─────────────────────────────────────────────────────────────┐
│                                                             │
│                                     EDITORIAL CONTENT       │
│                                     TITLE                   │
│                                     DESCRIPTION             │
│                                     BUTTONS                 │
│                                     SPECS                   │
│                                                             │
│            BACKGROUND IMAGE                                 │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

The content container should occupy approximately the right half of the viewport.

Suggested desktop structure:

* container max-width: approximately 1600px
* horizontal padding: responsive
* content aligned toward the right
* content width approximately 420–560px
* vertically centered or slightly below center depending on artwork

Use CSS Grid or Flexbox.

Prefer a simple layout such as:

```css
.hero-container {
  width: 100%;
  min-height: inherit;
  display: flex;
  align-items: center;
  justify-content: flex-end;
}
```

with the editorial block constrained in width.

═══════════════════════════════════════
CONTENT
═══════════════════════════════════════

Use:

```html
<h1 class="hero-title">
  <span>VENEZIANICO</span>
  <span>REDENTORE</span>
</h1>

<p class="hero-description">
  Um tributo à beleza mística do céu veneziano. O dial em autêntico vidro de Aventurina capta o
  brilho eterno das estrelas, unindo o requinte da lapidação artesanal ao coração mecânico do
  calibre Seiko NH35A.
</p>

<div class="hero-actions">
  <a href="#adquirir" class="btn-solid" id="btnHeroReserve">
    Reservar Edição
  </a>

  <a
    href="#especificacoes-detalhadas"
    class="btn-outline"
    id="btnHeroSpecs"
  >
    Especificações
  </a>
</div>

<div class="specs-bar">
  <div class="spec-item">
    <span class="spec-value">Seiko NH35A</span>
    <span class="spec-label">Calibre</span>
  </div>

  <div class="spec-item">
    <span class="spec-value">Cristal Safira</span>
    <span class="spec-label">Vidro</span>
  </div>

  <div class="spec-item">
    <span class="spec-value">Aço 316L</span>
    <span class="spec-label">Caixa</span>
  </div>
</div>
```

═══════════════════════════════════════
TITLE
═══════════════════════════════════════

The title remains split into two lines:

VENEZIANICO
REDENTORE

However:

DO NOT use gradient text.

Remove:

```css
.gradient-text
```

and any equivalent gradient-text implementation.

Do NOT use:

```css
background: linear-gradient(...);
background-clip: text;
-webkit-background-clip: text;
-webkit-text-fill-color: transparent;
```

The text must use a SOLID color.

For example:

```css
.hero-title {
  color: #ffffff;
}
```

If the supplied background requires a different solid text color for readability, use a single solid color consistent with the visual identity.

Do NOT dynamically tint the text according to the background.

═══════════════════════════════════════
TYPOGRAPHY
═══════════════════════════════════════

Suggested desktop typography:

Hero title:

* font-size: `clamp(44px, 5vw, 80px)`
* line-height: approximately `1.02`
* font-weight: 500–700
* letter-spacing: subtle
* solid color only

Title spans:

```css
.hero-title span {
  display: block;
}
```

Description:

* approximately 14–16px
* line-height around 1.7
* max-width approximately 480px
* solid secondary text color
* readable but visually subordinate to title

Do NOT apply gradient, blend mode, mask, glowing text, or animated text color.

═══════════════════════════════════════
BUTTONS
═══════════════════════════════════════

Keep:

* primary solid button
* secondary outline button

Primary:

* solid light background
* dark text
* clean rectangular design
* restrained hover

Secondary:

* transparent background
* simple solid border
* solid text

Hover effects may use:

* small translateY
* subtle background-color change
* subtle border-color change

Do NOT use:

* glow
* animated gradient
* glassmorphism
* blur
* neon shadow
* animated border
* shine sweep

Keep interaction refined and minimal.

═══════════════════════════════════════
SPECS BAR
═══════════════════════════════════════

Keep the three product specifications:

1. Seiko NH35A — Calibre
2. Cristal Safira — Vidro
3. Aço 316L — Caixa

Desktop:

* horizontal layout
* three columns/items
* subtle top separator
* generous spacing

The separator must be a simple solid/translucent border.

Do NOT use gradient borders.

═══════════════════════════════════════
REMOVE THE PREVIOUS VISUAL STAGE
═══════════════════════════════════════

Completely DELETE the previous right-side product stage.

Do NOT render:

```text
.hero-visual-right
.visual-backdrop
.ring
.ring-outer
.ring-inner
.ring-core-glow
.watch-display-wrapper
.watch-image-container
.watch-image
```

The product is now part of the BACKGROUND IMAGE itself.

There must NOT be a separate `<img>` of the watch floating over the background.

═══════════════════════════════════════
REMOVE GALAXY CANVAS
═══════════════════════════════════════

Completely remove:

```html
<canvas id="space-canvas"></canvas>
```

Do NOT implement `galaxy.js`.

Do NOT generate stars through JavaScript.

Do NOT generate particles.

Do NOT generate a procedural galaxy.

Do NOT use Canvas.

Do NOT use WebGL.

Do NOT use Three.js.

All visual environment details must already exist in the hero background image.

═══════════════════════════════════════
REMOVE NEBULAS
═══════════════════════════════════════

Completely remove:

```text
.nebula-purple
.nebula-blue
```

and any equivalent decorative layers.

Do NOT use:

* blurred circles
* glowing blobs
* CSS nebula
* ambient radial glow
* animated background lights

The background image is responsible for all atmosphere.

═══════════════════════════════════════
REMOVE RINGS
═══════════════════════════════════════

Completely remove:

* outer ring
* inner ring
* dotted ring
* dashed ring
* rotating ring
* core glow

Do NOT recreate these effects elsewhere.

No rotating geometric decorations should exist behind the product.

═══════════════════════════════════════
REMOVE WATCH TILT
═══════════════════════════════════════

Completely remove the previous mouse interaction.

Do NOT implement:

```text
mousemove watch tilt
rotateX
rotateY
translate3d mouse response
perspective tilt
lerp
targetRotateX
targetRotateY
targetTranslateX
targetTranslateY
```

The hero must NOT react to mouse position.

No fake 3D interaction is needed.

═══════════════════════════════════════
REMOVE LEVITATION
═══════════════════════════════════════

Do NOT use:

```css
animation: levitateWatch ...
```

or any equivalent floating animation.

There is no independent watch image to animate.

The background remains static.

═══════════════════════════════════════
REMOVE VISUAL MOTION
═══════════════════════════════════════

The hero background should remain visually stable.

Do NOT automatically add:

* parallax
* background zoom
* background pan
* floating
* mouse tracking
* perspective shift
* continuous scaling
* Ken Burns effect
* animated background position

This section is intentionally simple and editorial.

═══════════════════════════════════════
ASTRO MARKUP CONCEPT
═══════════════════════════════════════

The rendered Astro component should remain conceptually simple:

```astro
<section id="hero" class="hero-section">
  <div class="hero-container">
    <div class="hero-content">
      <h1 class="hero-title">
        <span>VENEZIANICO</span>
        <span>REDENTORE</span>
      </h1>

      <p class="hero-description">
        Um tributo à beleza mística do céu veneziano. O dial em autêntico vidro de Aventurina capta o
        brilho eterno das estrelas, unindo o requinte da lapidação artesanal ao coração mecânico do
        calibre Seiko NH35A.
      </p>

      <div class="hero-actions">
        <a href="#adquirir" class="btn-solid" id="btnHeroReserve">
          Reservar Edição
        </a>

        <a
          href="#especificacoes-detalhadas"
          class="btn-outline"
          id="btnHeroSpecs"
        >
          Especificações
        </a>
      </div>

      <div class="specs-bar">
        ...
      </div>
    </div>
  </div>
</section>
```

Keep the DOM minimal.

═══════════════════════════════════════
BACKGROUND ASSET IN ASTRO
═══════════════════════════════════════

Resolve the background using Astro rather than a hardcoded path.

The implementation may conceptually use:

```astro
---
const { backgroundImage } = Astro.props;
---
```

or an Astro local asset import following the existing project architecture.

If using a component prop, it may be bound through a CSS custom property or an Astro-compatible inline style.

Conceptually:

```astro
<section
  id="hero"
  class="hero-section"
  style={`--hero-background: url("${resolvedBackgroundSource}")`}
>
```

and:

```css
.hero-section {
  background-image: var(--hero-background);
}
```

The exact asset resolution mechanism must follow the real project.

Do NOT literally use placeholder paths.

═══════════════════════════════════════
DESKTOP LAYOUT
═══════════════════════════════════════

Suggested desktop behavior:

```text
width: 100%
min-height: 100vh / 100dvh

content:
  right aligned

max content width:
  approximately 480–560px

page padding:
  approximately 48–80px depending on viewport
```

The content must not be flush against the screen edge.

Maintain generous right padding.

Example conceptual distribution:

```text
LEFT / CENTER
background artwork / product

RIGHT ~35–45%
editorial content
```

Do NOT create a visible two-column card.

The background remains continuous behind the entire hero.

═══════════════════════════════════════
RESPONSIVE — TABLET
═══════════════════════════════════════

On medium-width screens:

* retain full-background image
* reduce horizontal padding
* allow editorial content width around 420–480px
* keep content primarily right aligned while space allows
* adjust background-position if necessary to preserve subject visibility

Do NOT add an overlay for readability.

If the artwork does not support text in a specific crop, adjust:

* background-position
* content width
* content placement

rather than adding a dark layer.

═══════════════════════════════════════
RESPONSIVE — MOBILE
═══════════════════════════════════════

On narrow screens:

* hero remains full-width
* background remains `cover`
* content may occupy more horizontal width
* horizontal padding approximately 20–24px
* buttons may stack vertically
* specs may wrap or stack if required
* title scales using `clamp()`

The editorial content may move toward the bottom-right or lower portion of the composition when necessary for readability.

Prefer adjusting composition positioning instead of adding overlays.

Do NOT introduce a mobile-specific gradient behind the text.

Do NOT add a mobile darkening layer.

═══════════════════════════════════════
READABILITY RULE
═══════════════════════════════════════

Text readability must be achieved through:

1. correct artwork composition
2. correct background positioning
3. suitable solid text color
4. text placement in negative space
5. restrained text-shadow only if absolutely necessary

Prefer NO text-shadow.

If a minimal text-shadow is genuinely required, it must remain extremely subtle and must NOT behave like a glow.

Do NOT solve readability by adding:

* overlay
* gradient
* backdrop blur
* translucent panel
* dark rectangle behind content

═══════════════════════════════════════
REMOVE OLD JAVASCRIPT
═══════════════════════════════════════

The following old behavior is no longer required:

* galaxy star generation
* DPR canvas resize
* star perspective projection
* depth sorting
* star twinkle
* flare rendering
* mouse galaxy inertia
* hero IntersectionObserver for canvas animation
* watch mouse tilt
* watch transform interpolation
* mouseleave transform reset

Do NOT create replacement JavaScript unless necessary.

The hero should preferably require ZERO client-side JavaScript.

═══════════════════════════════════════
DO NOT ADD
═══════════════════════════════════════

Absolutely do NOT add:

* canvas
* procedural stars
* separate watch PNG
* fake 3D watch
* perspective watch
* watch hover tilt
* floating watch
* rings
* orbit lines
* nebula
* particles
* gradient text
* gradient backgrounds
* background overlay
* text overlay panel
* vignette
* dark layer
* glassmorphism
* backdrop blur
* glow behind text
* mouse-follow effect
* scroll parallax
* animated hero background
* automatic zoom
* WebGL
* Three.js

═══════════════════════════════════════
ACCEPTANCE CHECKLIST
═══════════════════════════════════════

[ ] Astro `.astro` component

[ ] Only the `#hero` fold is implemented

[ ] One static background image covers the entire hero

[ ] Background image uses `cover`

[ ] Minimum height is 100vh / 100dvh

[ ] Existing Astro asset architecture is respected

[ ] No hardcoded asset paths

[ ] No galaxy canvas

[ ] No `galaxy.js`

[ ] No stars generated through JavaScript

[ ] No nebula elements

[ ] No decorative rings

[ ] No separate watch PNG

[ ] No fake 3D product stage

[ ] No watch tilt

[ ] No mouse tracking

[ ] No levitation

[ ] No WebGL

[ ] No Three.js

[ ] No overlay

[ ] No vignette

[ ] No darkening layer

[ ] No background gradient

[ ] No gradient combined with the background image

[ ] Editorial content positioned on the RIGHT

[ ] Title uses solid text colors

[ ] REDENTORE does NOT use gradient text

[ ] Description remains readable

[ ] Primary and secondary buttons retained

[ ] Product specs retained

[ ] Buttons remain visually simple

[ ] Responsive layout preserved

[ ] Mobile does NOT introduce an overlay or gradient

[ ] Background artwork remains visually untouched

═══════════════════════════════════════
FINAL VISUAL HIERARCHY
═══════════════════════════════════════

The final rendered hero should conceptually be:

BACKGROUND IMAGE
│
└── RIGHT-SIDE EDITORIAL CONTENT
├── title
├── description
├── actions
└── specifications

NOT:

BACKGROUND
├── canvas
├── nebulas
├── rings
├── independent watch image
├── overlays
└── text

The supplied background image is the complete visual artwork.

Keep the implementation restrained, component-based, editorial, static, and focused on the background artwork plus the right-side product content.
```````

Materiais · Aula 3

# Fundação, Header & Intro

Setup do projeto, o header fixo e a section de intro cinematográfica.Extra

## Fundação do projeto

Não é uma section do site — é o setup (arquivos, tokens, fontes, ordem do DOM) antes de montar components e sections.

### Prompt de bootstrap

1. 

  Prompt de código

#### Scaffold · tokens · ordem do DOM

  Rode isto primeiro. Depois: Component Header → Sections 1–7 → Component Footer → Extra Design System.

  

  

  Prompt de código

  

```
You are rebuilding a static luxury watch landing page that must match the production result of `./` with pixel-level fidelity of structure, tokens, copy, classes, IDs, motion, and responsive behavior.

═══════════════════════════════════════
PROJECT BRIEF
═══════════════════════════════════════
Brand: Venezianico — Redentore Avventurina 40 (Ref. 1221550)
Stack: plain static HTML + CSS + vanilla JS (NO React/Vue/Astro/Tailwind/Bootstrap unless already present)
Language of UI copy: mix of EN (nav) + PT-BR (hero/parallax/specs/footer) exactly as specified in later fold prompts
Aesthetic: quiet luxury, cosmic/aventurine night sky, deep navy/black, electric blue accents (#0055ff), sharp corners (no pills)

═══════════════════════════════════════
FILE STRUCTURE (create exactly)
═══════════════════════════════════════
./
  index.html
  style.css
  main.js
  galaxy.js
  watch.png                          ← hero product PNG (transparent)
  assets/
    1.png … 6.png                    ← parallax layers (chroma-key later removed / used as PNG with transparency)
    relogio-espacial.mp4   ← intro cinematic video
    logo.png ← header logo
  design-system.html                 ← optional living docs (do NOT ship .ds-* into product UI)

═══════════════════════════════════════
SOURCE OF TRUTH
═══════════════════════════════════════
1) Tokens + component CSS live in style.css (:root + classes)
2) Markup structure + exact copy live in index.html
3) Behaviors live in main.js + galaxy.js
4) design-system.html documents the system — ignore its `.ds-*` scaffold styles and ignore Cinzel/Inter if the docs <head> loads them

CRITICAL FONT RULE:
- Product UI fonts MUST be EB Garamond (display) + Montserrat (body) via Google Fonts import in style.css:
  @import url('https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400..800;1,400..800&family=Montserrat:ital,wght@0,100..900;1,100..900&display=swap');
- Do NOT use Cinzel/Inter for the live product UI even if index.html <head> preload mentions them; style.css import wins.

═══════════════════════════════════════
:root TOKENS (paste exactly into style.css)
═══════════════════════════════════════
:root {
  --bg-dark: #040208;
  --purple-deep: #030b1e;
  --purple-mid: #051433;
  --purple-bright: #0055ff;
  --purple-glow: rgba(0, 85, 255, 0.35);
  --lavender: #c6d7f0;
  --white: #ffffff;
  --text-secondary: rgba(198, 215, 240, 0.72);
  --border-light: rgba(0, 85, 255, 0.15);
  --border-active: rgba(198, 215, 240, 0.4);
  --max-width: 1600px;
  --font-display: 'EB Garamond', serif;
  --font-body: 'Montserrat', sans-serif;
  --heading-font-style: italic;
  --heading-letter-spacing: -0.02em;
  --rounded-button: 0.0rem;
  --ease-out: cubic-bezier(0.16, 1, 0.3, 1);
  --transition-normal: 0.35s cubic-bezier(0.16, 1, 0.3, 1);
  --transition-slow: 0.8s cubic-bezier(0.16, 1, 0.3, 1);
}

═══════════════════════════════════════
GLOBAL BASE CSS
═══════════════════════════════════════
- * { margin:0; padding:0; box-sizing:border-box; }
- html { font-size:16px; scroll-behavior:smooth; background:var(--bg-dark); }
- body { font-family:var(--font-body); background:var(--bg-dark); color:var(--white); overflow-x:hidden; -webkit-font-smoothing:antialiased; }
- h1–h6 inherit --font-display, italic via --heading-font-style, letter-spacing --heading-letter-spacing, weight 500
- img { max-width:100%; display:block; height:auto; }
- a { color:inherit; text-decoration:none; }
- button { font-family:inherit; background:none; border:none; color:inherit; cursor:pointer; }

═══════════════════════════════════════
PAGE ORDER (must match index.html DOM order)
═══════════════════════════════════════
1. header.site-header#siteHeader  (+ nav.mobile-menu#mobileMenu sibling)
2. main
   2.1 section.intro-section#intro
   2.2 section.parallax-section#artesanal
   2.3 section.hero-section#hero
   2.4 div.section.section-blends.section-full  (marquee)
   2.5 section.video-section.section-full
   2.6 section.specs-section#especificacoes-detalhadas
   2.7 section.gallery-section
3. footer.site-footer#contato
4. scripts: galaxy.js then main.js, both defer

═══════════════════════════════════════
index.html <head> META (exact content)
═══════════════════════════════════════
- lang="pt-BR"
- title: Venezianico Redentore Avventurina 40 — Ref. 1221550
- description: Explore o Venezianico Redentore Avventurina 40. Uma obra-prima com mostrador de vidro aventurina de Murano, caixa de aço 316L e movimento automático Seiko NH35A. Sinta a magia de Veneza.
- keywords: venezianico, redentore, avventurina, relogio de luxo, murano, seiko nh35a, relogio automatico, italia
- author: Venezianico
- og:title / og:description / og:image=watch.png / og:type=website
- link stylesheet style.css

═══════════════════════════════════════
HARD RULES FOR ALL FOLDS
═══════════════════════════════════════
- Reuse class names and IDs exactly (JS depends on them)
- Sharp buttons (--rounded-button: 0) — no rounded-full pills
- Only glass surface = header.scrolled
- No new color tokens, no purple SaaS themes, no Material UI, no card grids beyond gallery-item
- Prefer compositor transforms/opacity for motion
- Deliverables after this prompt: create the scaffold files with tokens + empty fold placeholders; then implement each fold with the dedicated prompts in order

NEGATIVE:
- Do not invent Heading 3 type roles beyond what CSS already has
- Do not replace EB Garamond/Montserrat
- Do not put Iconify into the product UI (only used on the course materials page)
- Do not rewrite as a framework SPA
```

Component

## Header

Componente global fixo (#siteHeader + #mobileMenu) — não é uma section do <main>.

![Preview — header](https://venezianico-astro.vercel.app/material/sections/header.png)Preview da section

### Prompt de build

1. 

  Prompt de código

#### Sticky glass header · #siteHeader

  Header + dropdowns + menu mobile, com scroll glass e toggle no main.js.

  

  

  Prompt de código

  

```
Build the HEADER + MOBILE MENU of the Venezianico luxury landing page with exact fidelity to index.html + style.css + main.js.

═══════════════════════════════════════
POSITION IN PAGE
═══════════════════════════════════════
First elements inside <body>, BEFORE <main>:
1) <header class="site-header" id="siteHeader">…</header>
2) <nav class="mobile-menu" id="mobileMenu" aria-label="Menu Mobile" aria-hidden="true">…</nav>

═══════════════════════════════════════
EXACT MARKUP STRUCTURE
═══════════════════════════════════════
<header class="site-header" id="siteHeader">
  <div class="header-inner">
    <div class="header-logo-container">
      <a href="#" class="logo" id="logo">
        <img src="assets/logo.png" alt="Venezianico" class="logo-image">
      </a>
    </div>

    <nav class="nav-links" aria-label="Navegação Principal">
      <div class="nav-item-dropdown">
        <a href="#" class="nav-dropdown-trigger">Our World <span class="chevron-arrow"></span></a>
        <div class="dropdown-menu">
          <a href="#">Our Story</a>
          <a href="#">Limited Editions</a>
          <a href="#">Journal</a>
          <a href="#">Inspiration</a>
          <a href="#">Values</a>
        </div>
      </div>
      <div class="nav-item-dropdown">
        <a href="#" class="nav-dropdown-trigger">Collections <span class="chevron-arrow"></span></a>
        <div class="dropdown-menu">
          <a href="#">All Watches</a>
          <a href="#hero">Redentore</a>
          <a href="#">Arsenale</a>
          <a href="#">Nereide</a>
          <a href="#">Bucintoro</a>
        </div>
      </div>
      <a href="#artesanal">Our Atelier</a>
      <a href="#contato">Retailers</a>
    </nav>

    <div class="header-secondary-actions">
      <!-- Search SVG icon 20×20, stroke currentColor, stroke-width 2, viewBox 0 0 22 22 -->
      <a href="#pesquisa" class="header-icon-link" aria-label="Pesquisa">…svg.header-icon…</a>
      <!-- Account SVG -->
      <a href="#conta" class="header-icon-link" aria-label="Minha Conta">…svg.header-icon…</a>
      <!-- Cart SVG + <span class="cart-badge">0</span> -->
      <a href="#carrinho" class="header-icon-link" aria-label="Carrinho de Compras">…svg…<span class="cart-badge">0</span></a>

      <button class="menu-toggle" id="menuToggle" aria-label="Abrir Menu de Navegação" aria-expanded="false" aria-controls="mobileMenu">
        <span></span><span></span><span></span>
      </button>
    </div>
  </div>
</header>

<nav class="mobile-menu" id="mobileMenu" aria-label="Menu Mobile" aria-hidden="true">
  <a href="#">Our World</a>
  <a href="#hero">Collections</a>
  <a href="#artesanal">Our Atelier</a>
  <a href="#contato">Retailers</a>
</nav>

Use the exact SVG paths from index.html for search/account/cart (do not invent different icons).

═══════════════════════════════════════
CSS REQUIREMENTS (exact)
═══════════════════════════════════════
.site-header
- position:fixed; top/left/right:0; z-index:100; height:80px
- transparent background + transparent border initially
- transition on background/border/backdrop-filter: var(--transition-normal)

.site-header.scrolled
- background: rgba(4,2,8,0.65)
- border-color: var(--border-light)
- backdrop-filter: blur(15px) saturate(180%)
THIS IS THE ONLY GLASS SURFACE ON THE SITE.

.header-inner
- max-width: var(--max-width); margin:0 auto; padding:0 80px
- display:grid; grid-template-columns: 1fr auto 1fr; align-items:center

.logo-image → width:155px
.logo:hover → opacity:0.85

.nav-links → display:flex; gap:32px
.nav-links a → 12px / 700 / letter-spacing 0.1em / uppercase / color var(--text-secondary)
.nav-links a::after → 1px gradient underline (transparent → --purple-bright → transparent) expanding from center on hover
.nav-links a:hover → color white; ::after width 100% left 0

Dropdowns
- .chevron-arrow: 6×6 CSS borders rotated 45deg; on hover parent rotate to -135deg translateY(-2px)
- .dropdown-menu: absolute; bg #0b0813; border rgba(255,255,255,.08); padding 16px 20px; min-width 220px; gap 12px
  default opacity 0 / visibility hidden / translateY(10px); on .nav-item-dropdown:hover become visible translateY(0)
- dropdown links 11px uppercase muted → white on hover; hide their ::after underline

Icons
- .header-secondary-actions gap 24px, justify flex-end
- icons color --text-secondary → white on hover
- .cart-badge: 13×13 circle #0055ff, font 8px/700, top -4px right -6px, glow box-shadow

.menu-toggle
- display:none by default; 40×40; 3 white bars widths 24/18/20, height 2px, gap 6px
- .open morphs to X (span1 +45deg, span2 opacity 0, span3 -45deg)

.mobile-menu
- fixed inset 0; bg --bg-dark; z-index 99; centered column gap 32px
- default opacity 0 / pointer-events none / scale(1.05)
- .open → opacity 1 / pointer-events auto / scale(1)
- links: EB Garamond 28px uppercase letter-spacing 0.15em muted → white + translateY(-2px) hover

Breakpoints
- ≤1200px: header-inner padding 0 40px
- ≤1024px: header height 70px; .menu-toggle display:flex; .nav-links display:none; header-inner becomes flex space-between
- ≤580px: padding 0 24px; hide Pesquisa + Minha Conta icon links; actions gap 16px

═══════════════════════════════════════
JS (main.js) — REQUIRED BEHAVIORS
═══════════════════════════════════════
1) Sticky glass:
   on scroll (and on load): if window.scrollY > 20 → header.classList.add('scrolled') else remove

2) Mobile menu toggle on #menuToggle click:
   toggle .open on button + menu
   when open: document.body.style.overflow = 'hidden'
   when closed: overflow = ''
   also sync aria-expanded / aria-hidden
   clicking any mobile link closes menu + restores overflow

═══════════════════════════════════════
ACCEPTANCE CHECKLIST
═══════════════════════════════════════
[ ] Fixed header overlays intro video
[ ] Transparent at top; frosted glass after 20px scroll
[ ] Desktop shows centered nav with 2 hover dropdowns
[ ] Mobile ≤1024 shows hamburger → fullscreen menu
[ ] Cart badge shows 0
[ ] Logo file path correct
[ ] No new button styles; no solid black header shortcut
[ ] IDs: siteHeader, logo, menuToggle, mobileMenu preserved
```

Section

## Section 1 — Intro cinematográfica

Primeira section do site: #intro / .intro-section. O prompt de vídeo (asset) e o de build ficam aqui, em blocos separados.

### Prompt de vídeo

1. 

  Prompt de vídeo

#### Luxury cinematic product video

  Gera o MP4 do relógio no cosmos. Salve em assets/relogio-espacial.mp4.

  

  

  

  Preview · resultado do prompt

  

  Prompt de vídeo

  

```
Create a premium cinematic luxury product video using the provided reference images as strict visual anchors. The video must preserve the exact same watch and the exact same visual identity shown in the references. The watch design, proportions, materials, colors, reflections, finishes, and minimal dial layout must remain completely unchanged throughout the entire video.

The watch must be reproduced with extreme fidelity and must match the reference product exactly. It is an ultra-minimal luxury dress watch with a clean, refined, sophisticated, and celestial aesthetic. The case is round, slim, elegant, and polished stainless steel or polished silver-tone metal, with smooth sculpted lugs and a highly reflective mirror-like finish. The crystal is a prominent domed crystal with a smooth curved profile, giving the watch a refined, elevated, almost glass-bubble appearance. The crown is positioned at 3 o’clock, medium-sized, fluted, metallic, and elegant, matching the case finish.

The dial is extremely minimal and must remain exactly like the reference. It has NO numerals, NO hour markers, NO minute track, NO indices, and NO complications. The dial contains only the hands and a very small logo near the 12 o’clock position. Nothing else should be added to the dial. The dial surface is a deep midnight blue / dark navy celestial texture, resembling a starry night sky or aventurine-like sparkle finish, with very fine subtle speckled star-like particles distributed across the surface. The dial must feel cosmic, elegant, deep, and luxurious, but still minimal and clean. The logo near 12 o’clock is very small, bright, refined, and isolated, with no surrounding text. Preserve this exact minimalist balance.

The watch hands must remain exactly the same: slim, sharp, polished silver dauphine-style or faceted pointed hands, highly refined and elegant, with a clean central seconds hand. The hands are minimalist and sophisticated, with no lume, no oversized shapes, and no redesign. Their proportions, polishing, angles, and placement must remain faithful to the reference.

The strap must remain exactly the same as the reference: a dark navy blue leather strap with a smooth, clean, premium finish and subtle natural leather grain. The leather should look soft, refined, elegant, and luxurious, not sporty or rugged. The strap is slim to medium in width, understated, and perfectly matched to the dress-watch aesthetic. Preserve its exact color tone, thickness, curvature, and texture. Do not change the strap material, color, stitching style, or shape.

The overall style of the watch is premium, elegant, quiet luxury, minimal, celestial, and high-end. It should feel like a refined luxury watch inspired by the night sky, with a strong sense of restraint and sophistication. The product must not become more complex, more technical, more sporty, or more decorative than it already is.

The video must begin by following the provided starting reference frame with very high fidelity, and end by matching the provided final reference frame with very high fidelity. If additional reference frames are provided, use them as intermediate visual anchors to guide the motion and preserve consistency. The animation should feel like a seamless cinematic transition between these exact views of the same watch. The watch must stay physically consistent at every moment.

The background must remain in the same visual universe as the references: a dark cosmic / galactic environment with elegant swirling star trails, deep black and navy tones, subtle spatial depth, refined particles, and a premium celestial atmosphere. The background should feel luxurious and immersive, like a high-end galaxy vortex, but it must never overpower the watch. It should support the product, not distract from it. Keep the same sophisticated dark-space mood shown in the reference images.

The watch is the only hero object in the video. No additional products, no people, no hands, no accessories, and no foreground objects are allowed. Only the watch and the cosmic background should appear.

The camera motion must be smooth, slow, cinematic, and precise. The watch should appear to float in space with elegant controlled movement. The video may include subtle orbiting camera motion, gentle product rotation, close-up reveals of the domed crystal, polished case edges, the slim crown, the celestial dial texture, and the navy leather strap. Reflections across the crystal and polished metal should be subtle, realistic, premium, and controlled. The product must feel expensive, timeless, and visually striking.

The video should preserve the exact same luxury aesthetic shown in the references:
- ultra-minimal dial
- no markers or numerals
- only hands and a small logo on the dial
- deep starry blue dial texture
- polished silver-tone round case
- domed crystal
- elegant fluted crown
- dark navy leather strap with subtle grain
- clean, sophisticated, quiet-luxury styling
- no design alterations of any kind

The initial frame must be matched as closely as possible to the first reference image. The final frame must be matched as closely as possible to the last reference image. The watch identity must remain exactly the same across the entire sequence.

The final result should feel like a luxury watch commercial set inside a premium galactic universe: elegant, atmospheric, visually impactful, realistic, polished, minimal, and expensive.

NEGATIVE PROMPT: do not modify the watch, do not redesign the product, do not change the case shape, do not change the lugs, do not change the crown, do not change the domed crystal, do not change the strap color, do not change the strap material, do not change the strap thickness, do not add stitching details that are not present, do not change the dial color, do not change the dial texture, do not remove the celestial sparkle effect, do not add numerals, do not add hour markers, do not add minute markers, do not add complications, do not add date window, do not add subdials, do not add text, do not add branding text, do not add extra logos, do not alter the hands, do not change the hand shape, do not distort the watch, do not stretch the watch, do not warp the watch, do not alter proportions, do not add a bezel design that is not present, do not make it sporty, do not make it rugged, do not make it futuristic-tech, do not make it bulky, do not add extra objects, do not add people, do not add hands holding the watch, do not add planets in the foreground, do not add spaceships, do not add smoke, do not add fire, do not add explosions, do not add typography, do not add subtitles, do not add interface elements, do not add watermarks, do not duplicate the watch, do not create multiple watches, do not change the background identity into something colorful or chaotic, do not use shaky camera, do not use chaotic motion, do not use low quality rendering, do not make it cartoonish, do not make it stylized, do not lose fidelity to the initial frame, do not lose fidelity to the final frame.

═══════════════════════════════════════
DELIVERY FOR THIS PROJECT
═══════════════════════════════════════
Export as MP4 1080p (or higher), cinematic 16:9 or 9:16 only if references demand — the site uses object-fit:cover in a 100vh stage, so keep subject centered.
Save as: assets/relogio-espacial.mp4
Then implement the Intro fold with the Build prompt in this same section.
```

### Prompt de build

1. 

  Prompt de código

#### Build · #intro

  Monta a section full-viewport (vídeo + overlay + desaceleração no JS). Sem texto por cima.

  

  

  Prompt de código

  

```
Build the INTRO CINEMATIC FOLD exactly like index.html + style.css + main.js. Any AI must reproduce the same opening fold as the live site.

═══════════════════════════════════════
ROLE IN THE PAGE
═══════════════════════════════════════
- First child of <main>
- DOM order: header → mobile-menu → main > #intro → #artesanal → #hero → marquee → ambient video → specs → gallery → footer
- Purpose: silent full-viewport product film. NO UI chrome, NO logo, NO headline, NO CTA on top of the video in the live page.

═══════════════════════════════════════
COPY / CONTENT
═══════════════════════════════════════
Fallback text inside <video>: "Seu navegador não suporta a reprodução de vídeos."
Overlay is empty (aria-hidden="true").

═══════════════════════════════════════
EXACT HTML (paste structure)
═══════════════════════════════════════
<section class="intro-section" id="intro">
  <video id="introVideo" autoplay muted playsinline class="intro-video-bg">
    <source src="assets/relogio-espacial.mp4" type="video/mp4">
    Seu navegador não suporta a reprodução de vídeos.
  </video>
  <div class="intro-overlay" aria-hidden="true"></div>
</section>

ATTRIBUTE RULES
- MUST have: id="introVideo", autoplay, muted, playsinline, class="intro-video-bg"
- MUST NOT have: loop, controls, poster text overlays, sibling headings
- Source path exact (or equivalent local filename if you rename consistently everywhere)

═══════════════════════════════════════
CSS — implement these rules in style.css
═══════════════════════════════════════
.intro-section {
  position: relative;
  width: 100%;
  height: 100vh;
  overflow: hidden;
  display: flex;
  justify-content: center;
  align-items: center;
  background-color: #000000;
}

.intro-video-bg {
  position: absolute;
  top: 50%;
  left: 50%;
  width: 100%;
  height: 100%;
  object-fit: cover;
  transform: translate(-50%, -50%);
  z-index: 1;
}

.intro-overlay {
  position: absolute;
  inset: 0;
  background: radial-gradient(circle, rgba(4, 2, 8, 0.25) 0%, rgba(4, 2, 8, 0.8) 100%);
  z-index: 2;
  pointer-events: none;
}

NOTE: style.css may also contain unused .intro-content / .intro-title / .btn-scroll-down rules from earlier experiments. Do NOT render those elements in index.html. Live fold is video + overlay only.

═══════════════════════════════════════
JS — main.js intro block (exact behavior)
═══════════════════════════════════════
document.getElementById('introVideo') listeners:

1) timeupdate:
   duration = introVideo.duration
   currentTime = introVideo.currentTime
   if duration > 0:
     timeLeft = duration - currentTime
     if 0 < timeLeft < 2.5:
       rate = 0.15 + (timeLeft / 2.5) * 0.85
       introVideo.playbackRate = Math.max(0.15, Math.min(1.0, rate))
     else:
       introVideo.playbackRate = 1.0

2) ended:
   introVideo.pause()
   introVideo.playbackRate = 0.15

Result: cinematic open → decelerates in last 2.5s → freezes on last frame → user scrolls to parallax.

═══════════════════════════════════════
ASSET PIPELINE
═══════════════════════════════════════
Generate the MP4 with the Video prompt in this same materials section (reference-locked watch + galaxy).
Export 1080p+, subject centered (object-fit:cover crops edges).
Save to assets/relogio-espacial.mp4

═══════════════════════════════════════
ACCEPTANCE CHECKLIST
═══════════════════════════════════════
[ ] 100vh black stage, video covers viewport
[ ] Soft radial vignette rgba(4,2,8)
[ ] Zero text/UI above the film
[ ] Autoplay muted works; no loop
[ ] Last 2.5s slow-mo; ends frozen
[ ] id introVideo preserved for JS
[ ] Next sibling fold is #artesanal
```

Materiais · Aula 4

# Parallax Tempo & Natureza

Aprofundando na section de parallax: as 6 camadas de imagem e o prompt de build.Section

## Section 2 — Parallax Tempo & Natureza

Segunda section: #artesanal / .parallax-section. Prompts de imagem das 6 camadas e prompt de build, em blocos separados.

![Preview — parallax](https://venezianico-astro.vercel.app/material/sections/parallax.png)Preview da section

### Prompt base (imagens)

1. 

  Prompt de foto

#### Instrução obrigatória · todas as camadas

  Bloco comum no início de cada prompt de camada. Já vai embutido ao copiar os prompts abaixo.

  

  

  Prompt de foto

  

```
Instrução obrigatória: preserve exatamente a composição original da imagem, sem alterar layout, enquadramento, proporção, perspectiva, recorte, escala, posição dos elementos ou profundidade. Não mover nada e não criar novos volumes. Altere apenas a aparência visual: materiais, texturas, cores e acabamento da paisagem. O cenário deve parecer um ambiente lunar / extraterrestre, completamente árido e mineral. Não pode existir grama, vegetação, árvores, folhas, musgo ou qualquer elemento terrestre verde. Toda área transparente deve ser preenchida com verde chroma key puro, forte, uniforme, sem gradiente e sem textura.

Após gerar cada camada: remova o chroma key verde e exporte PNG transparente como assets/1.png … assets/6.png (1 = frente / rochas, 6 = fundo / horizonte). No CSS do site as camadas recebem filter grayscale(100%) brightness(0.68) contrast(1.15).
```

### Prompts por camada

1. 

  Prompt de foto

#### Camada 1 — pessoa no topo da rocha

  assets/1.png · p-layer1 (frente)

  

  

  ![Antes — camada 1](https://venezianico-astro.vercel.app/material/imagesPrompts/nature-1.png)Antes→

  ![Depois — camada 1](https://venezianico-astro.vercel.app/material/imagesPrompts/1.png)Depois

  

  Prompt de foto

  

```
[coloque a imagem original aqui] [coloque a imagem de referência aqui]

Instrução obrigatória: preserve exatamente a composição original da imagem, sem alterar layout, enquadramento, proporção, perspectiva, recorte, escala, posição dos elementos ou profundidade. Não mover nada e não criar novos volumes. Altere apenas a aparência visual: materiais, texturas, cores e acabamento da paisagem. O cenário deve parecer um ambiente lunar / extraterrestre, completamente árido e mineral. Não pode existir grama, vegetação, árvores, folhas, musgo ou qualquer elemento terrestre verde. Toda área transparente deve ser preenchida com verde chroma key puro, forte, uniforme, sem gradiente e sem textura.

Edite esta imagem preservando exatamente o mesmo layout, enquadramento, recorte, proporção, posição da montanha e escala dos elementos. Não altere nada na composição. Troque apenas a aparência da cena para que ela se torne um ambiente lunar / extraterrestre. A rocha deve parecer uma formação mineral da Lua, seca, áspera, craterada, empoeirada, sem qualquer traço de vegetação. Não pode haver grama, musgo, mato ou verde sobre as pedras. A superfície deve ter textura de poeira lunar, rocha vulcânica seca, pequenas crateras, erosão dura e material rochoso em tons de cinza, grafite, chumbo e cinza-claro. A pessoa no topo deve ser substituída por um astronauta, mantendo a mesma posição, escala e leitura visual geral. Onde houver transparência, preencher com verde chroma key bem vivo, puro, uniforme e sem textura.

Export final: assets/1.png (p-layer1, z-index 60, foreground). Preserve alpha after chroma-key removal.
```

1. 

  Prompt de foto

#### Camada 2 — rochas em primeiro plano

  assets/2.png · p-layer2

  

  

  ![Antes — camada 2](https://venezianico-astro.vercel.app/material/imagesPrompts/nature-2.png)Antes→

  ![Depois — camada 2](https://venezianico-astro.vercel.app/material/imagesPrompts/2.png)Depois

  

  Prompt de foto

  

```
[coloque a imagem original aqui] [coloque a imagem de referência aqui]

Instrução obrigatória: preserve exatamente a composição original da imagem, sem alterar layout, enquadramento, proporção, perspectiva, recorte, escala, posição dos elementos ou profundidade. Não mover nada e não criar novos volumes. Altere apenas a aparência visual: materiais, texturas, cores e acabamento da paisagem. O cenário deve parecer um ambiente lunar / extraterrestre, completamente árido e mineral. Não pode existir grama, vegetação, árvores, folhas, musgo ou qualquer elemento terrestre verde. Toda área transparente deve ser preenchida com verde chroma key puro, forte, uniforme, sem gradiente e sem textura.

Edite esta imagem sem mudar absolutamente nada da composição original. Preserve o mesmo enquadramento, os mesmos recortes, a mesma profundidade, a mesma posição das montanhas e a mesma escala dos relevos. Apenas transforme a aparência do ambiente em uma paisagem lunar / alienígena. Remova completamente qualquer sinal de vegetação, grama, árvores, arbustos ou solo terrestre. O cenário deve ser 100% árido e mineral, com pedras secas, poeira lunar, crateras sutis, rochas ásperas e relevo geológico extraterrestre. As superfícies devem ser rochosas e frias, com tons de cinza, grafite, cinza escuro, cinza-claro e areia acinzentada. Não usar verde natural em nenhuma parte da paisagem. As áreas transparentes devem ser preenchidas com verde chroma key puro, chapado, uniforme, sem gradiente e sem detalhes.

Export final: assets/2.png (p-layer2, z-index 50). Preserve alpha after chroma-key removal.
```

1. 

  Prompt de foto

#### Camada 3 — formações intermediárias

  assets/3.png · p-layer3

  

  

  ![Antes — camada 3](https://venezianico-astro.vercel.app/material/imagesPrompts/nature-3.png)Antes→

  ![Depois — camada 3](https://venezianico-astro.vercel.app/material/imagesPrompts/3.png)Depois

  

  Prompt de foto

  

```
[coloque a imagem original aqui] [coloque a imagem de referência aqui]

Instrução obrigatória: preserve exatamente a composição original da imagem, sem alterar layout, enquadramento, proporção, perspectiva, recorte, escala, posição dos elementos ou profundidade. Não mover nada e não criar novos volumes. Altere apenas a aparência visual: materiais, texturas, cores e acabamento da paisagem. O cenário deve parecer um ambiente lunar / extraterrestre, completamente árido e mineral. Não pode existir grama, vegetação, árvores, folhas, musgo ou qualquer elemento terrestre verde. Toda área transparente deve ser preenchida com verde chroma key puro, forte, uniforme, sem gradiente e sem textura.

Use esta imagem como base e preserve exatamente a composição original: mesmo recorte, mesmas proporções, mesma perspectiva, mesma profundidade e mesma posição de todos os elementos. Não alterar layout nem silhueta dos relevos. Apenas substitua a aparência da paisagem terrestre por um ambiente lunar / extraterrestre. Toda vegetação deve desaparecer completamente. Não pode haver grama, floresta, árvores, musgo ou qualquer elemento orgânico. O solo e as formações devem parecer feitos de rocha seca, pedra mineral, poeira lunar e superfícies crateradas. As montanhas devem ter aparência dura, árida, áspera e inóspita, com tons de cinza, grafite, chumbo e reflexos frios. O resultado deve lembrar a superfície da Lua, não uma montanha terrestre. Onde houver transparência, preencher com verde chroma key intenso, uniforme, sem gradiente e sem textura.

Export final: assets/3.png (p-layer3, z-index 40). Preserve alpha after chroma-key removal.
```

1. 

  Prompt de foto

#### Camada 4 — faixa larga ao fundo

  assets/4.png · p-layer4

  

  

  ![Antes — camada 4](https://venezianico-astro.vercel.app/material/imagesPrompts/nature-4.png)Antes→

  ![Depois — camada 4](https://venezianico-astro.vercel.app/material/imagesPrompts/4.png)Depois

  

  Prompt de foto

  

```
[coloque a imagem original aqui] [coloque a imagem de referência aqui]

Instrução obrigatória: preserve exatamente a composição original da imagem, sem alterar layout, enquadramento, proporção, perspectiva, recorte, escala, posição dos elementos ou profundidade. Não mover nada e não criar novos volumes. Altere apenas a aparência visual: materiais, texturas, cores e acabamento da paisagem. O cenário deve parecer um ambiente lunar / extraterrestre, completamente árido e mineral. Não pode existir grama, vegetação, árvores, folhas, musgo ou qualquer elemento terrestre verde. Toda área transparente deve ser preenchida com verde chroma key puro, forte, uniforme, sem gradiente e sem textura.

Edite esta imagem preservando rigorosamente o mesmo layout, recorte, enquadramento, posição das montanhas, profundidade e proporção. Não mover nada. Troque somente os materiais, texturas, cores e acabamento do cenário. Transforme a paisagem em um relevo lunar / extraterrestre, completamente árido, sem qualquer sinal de vida. Não pode existir grama, vegetação, floresta, musgo ou áreas verdes naturais. O relevo deve parecer seco, empoeirado, mineral e rochoso, com textura craterada e aparência geológica alienígena. Use tons de cinza, grafite, cinza-pedra, chumbo e variações frias. A iluminação pode continuar coerente com a imagem original, mas o material das montanhas deve parecer lunar. Todas as áreas transparentes devem ser preenchidas com verde chroma key puro, forte e uniforme, sem textura.

Export final: assets/4.png (p-layer4, z-index 30). Preserve alpha after chroma-key removal.
```

1. 

  Prompt de foto

#### Camada 5 — montanhas distantes

  assets/5.png · p-layer5

  

  

  ![Antes — camada 5](https://venezianico-astro.vercel.app/material/imagesPrompts/nature-5.png)Antes→

  ![Depois — camada 5](https://venezianico-astro.vercel.app/material/imagesPrompts/5.png)Depois

  

  Prompt de foto

  

```
[coloque a imagem original aqui] [coloque a imagem de referência aqui]

Instrução obrigatória: preserve exatamente a composição original da imagem, sem alterar layout, enquadramento, proporção, perspectiva, recorte, escala, posição dos elementos ou profundidade. Não mover nada e não criar novos volumes. Altere apenas a aparência visual: materiais, texturas, cores e acabamento da paisagem. O cenário deve parecer um ambiente lunar / extraterrestre, completamente árido e mineral. Não pode existir grama, vegetação, árvores, folhas, musgo ou qualquer elemento terrestre verde. Toda área transparente deve ser preenchida com verde chroma key puro, forte, uniforme, sem gradiente e sem textura.

Transforme esta imagem em uma camada de fundo lunar / extraterrestre, preservando integralmente a composição original. Não altere o recorte, a escala, a posição do horizonte, a perspectiva ou o layout. Apenas mude as texturas, materiais e cores. A montanha distante deve parecer uma formação mineral árida, com aparência seca, rochosa, poeirenta e levemente craterada. Remova completamente qualquer aparência de mata, árvores, vegetação ou grama. O ambiente deve ser totalmente inóspito, semelhante à Lua, com tons de cinza, grafite, cinza-claro, cinza escuro e poeira mineral. Nada de verde natural no relevo. Onde houver transparência, preencher com verde chroma key puro, uniforme, sem gradiente e sem textura.

Export final: assets/5.png (p-layer5, z-index 20). Preserve alpha after chroma-key removal.
```

1. 

  Prompt de foto

#### Camada 6 — horizonte / fundo

  assets/6.png · p-layer6

  

  

  ![Antes — camada 6](https://venezianico-astro.vercel.app/material/imagesPrompts/nature-6.png)Antes→

  ![Depois — camada 6](https://venezianico-astro.vercel.app/material/imagesPrompts/6.png)Depois

  

  Prompt de foto

  

```
[coloque a imagem original aqui] [coloque a imagem de referência aqui]

Instrução obrigatória: preserve exatamente a composição original da imagem, sem alterar layout, enquadramento, proporção, perspectiva, recorte, escala, posição dos elementos ou profundidade. Não mover nada e não criar novos volumes. Altere apenas a aparência visual: materiais, texturas, cores e acabamento da paisagem. O cenário deve parecer um ambiente lunar / extraterrestre, completamente árido e mineral. Não pode existir grama, vegetação, árvores, folhas, musgo ou qualquer elemento terrestre verde. Toda área transparente deve ser preenchida com verde chroma key puro, forte, uniforme, sem gradiente e sem textura.

Edite esta imagem sem mudar absolutamente nada da composição: preserve o mesmo recorte, o mesmo formato da camada, a mesma posição do horizonte e a mesma proporção. Não alterar layout, escala ou perspectiva. Apenas transforme o relevo em um cenário lunar / extraterrestre. A superfície deve parecer mineral, rochosa, árida e desolada, com textura de poeira lunar e formações secas ao fundo. Remova totalmente qualquer leitura de floresta, vegetação, grama ou ambiente terrestre. O resultado precisa parecer um planeta semelhante à Lua, com tons frios e neutros como cinza, grafite, chumbo e poeira clara. Todas as áreas transparentes devem ser preenchidas com um verde chroma key forte, puro, uniforme e sem gradiente.

Export final: assets/6.png (p-layer6, z-index 10, background). Preserve alpha after chroma-key removal.
```

### Prompt de build

1. 

  Prompt de código

#### Build · #artesanal

  Sticky parallax 6 camadas + texto entre as camadas 2 e 1 + algoritmo rAF do main.js.

  

  

  Prompt de código

  

```
Build the PARALLAX LANDSCAPE FOLD (`#artesanal`) exactly like index.html + style.css + main.js.

═══════════════════════════════════════
POSITION
═══════════════════════════════════════
Second fold inside <main>, after #intro, before #hero.
<section class="parallax-section" id="artesanal">

═══════════════════════════════════════
EXACT MARKUP
═══════════════════════════════════════
<section class="parallax-section" id="artesanal">
  <div class="parallax-container">
    <img src="assets/6.png" alt="Céu e Distância" class="parallax-layer layer-6" id="p-layer6" style="z-index:10;">
    <img src="assets/5.png" alt="Montanhas Distantes" class="parallax-layer layer-5" id="p-layer5" style="z-index:20;">
    <img src="assets/4.png" alt="Montanhas Intermediárias" class="parallax-layer layer-4" id="p-layer4" style="z-index:30;">
    <img src="assets/3.png" alt="Montanhas Próximas" class="parallax-layer layer-3" id="p-layer3" style="z-index:40;">
    <img src="assets/2.png" alt="Montanhas em Foco" class="parallax-layer layer-2" id="p-layer2" style="z-index:50;">

    <div class="parallax-text-overlay" id="p-text" style="z-index:55;">
      <div class="parallax-badge">Tradição Murano</div>
      <h2 class="parallax-title">Tempo & Natureza</h2>
      <p class="parallax-description">A aventurina surgiu de forma acidental e mágica no século XVII.
        Redentore traz essa mesma essência: o encontro harmônico entre a tradição dos mestres de Murano
        e a precisão da relojoaria moderna.</p>
    </div>

    <img src="assets/1.png" alt="Rochas de Primeiro Plano" class="parallax-layer layer-1" id="p-layer1" style="z-index:60;">
  </div>
</section>

Layer order (back → front): 6,5,4,3,2, TEXT, 1
IDs p-layer1…p-layer6 and p-text are MANDATORY (main.js).

Assets come from the Image prompts in this section (lunar conversion + chroma key cleanup → transparent PNGs named 1.png…6.png).

═══════════════════════════════════════
CSS (exact)
═══════════════════════════════════════
.parallax-section
- position:relative; height:300vh; background:var(--bg-dark)
- border-top:1px solid var(--border-light); z-index:5
- content-visibility:auto

.parallax-container
- position:sticky; top:0; height:100vh / 100dvh; width:100%; overflow:hidden
- flex center
- ::after fade: absolute bottom 0; height 280px; z-index 65
  background: linear-gradient(to top, #000 0%, transparent 100%); pointer-events:none

.parallax-layer
- position:absolute; bottom:-32%; left:-8%; width:116%; height:160%; max-width:none
- object-fit:cover; object-position:center bottom; pointer-events:none
- filter: grayscale(100%) brightness(0.68) contrast(1.15)
- will-change:transform; transform-style:preserve-3d; backface-visibility:hidden
- NO transform CSS transition (JS drives every frame)

.layer-6 special: top:-8%; bottom:auto; same width/height

.parallax-text-overlay
- absolute; top:50%; left:50%; transform:translate(-50%,-50%)
- flex column center; text-align:center; padding:0 40px; max-width:800px
- opacity:0 initially; transition:none (JS controls opacity/blur/transform)

.parallax-badge → 11px/600/0.25em uppercase lavender; margin-bottom 16px
.parallax-title → EB Garamond clamp(36px,5vw,64px)/500/1.1 white; text-shadow 0 0 40px rgba(0,0,0,.95); mb 24px
.parallax-description → 15px/1.8/300 --text-secondary; max-width 600px; text-shadow 0 4px 15px rgba(0,0,0,.95)

Responsive
- ≤1024: section height 180vh; text overlay top 25%; title mb 16px; desc 14px/1.7
- ≤580: overlay top 20%; padding 0 24px; title 32px

═══════════════════════════════════════
JS PARALLAX (main.js) — exact algorithm
═══════════════════════════════════════
pLayers order array: [p-layer1, p-layer2, p-layer3, p-layer4, p-layer5, p-layer6]
maxOffsets px: [880, 660, 440, 250, 100, 15]  // foreground moves most

On scroll/resize via rAF:
  progress = clamp( -rect.top / (sectionHeight - viewHeight), 0, 1 )
  factor = 1 - progress
  each layer i:
    yTranslate = maxOffsets[i] * factor
    scale = 1 + (0.09 * factor * (6 - i) / 5)
    transform = translate3d(0, yTranslate px, 0) scale(scale)

Text overlay (#p-text):
  textOffset = 240 * factor
  if progress > 0.08:
    t = min(1, (progress - 0.08) / 0.20)
    opacity = t; blur = 12 * (1 - t)
  else opacity 0, blur 12
  transform: translate(-50%, calc(-50% + textOffset px))
  filter: blur(...) or none
  NO fade-out after appearing

═══════════════════════════════════════
ACCEPTANCE
═══════════════════════════════════════
[ ] Sticky 100vh stage inside 300vh scroll track
[ ] 6 layers + text between 2 and 1
[ ] Grayscale/dark filter on layers
[ ] Bottom black fade
[ ] Text “Tradição Murano / Tempo & Natureza” fades in with blur→sharp
[ ] Smooth rAF parallax, no CSS transform transitions fighting JS
```

Materiais · Aula 5

# Hero

Aprofundando na Hero: a imagem de fundo editorial e o prompt de build da section.Section

## Section 3 — Hero

Terceira section: #hero / HeroProduct.astro — hero estática editorial em Astro com fundo único, sem canvas/tilt/overlay e conteúdo alinhado à direita.

![Preview — abaixoParallax](https://venezianico-astro.vercel.app/material/sections/abaixoParallax.png)Preview da section

### Prompts de imagem & build

1. 

  Prompt de imagem

#### Fundo da Hero · girlsWatch

  Gera a foto editorial cinematic 16:9 da mulher com relógio Venezianico para o fundo estático da Hero.

  

  

  ![Referência Master — girlsWatch](https://venezianico-astro.vercel.app/material/imagesPrompts/girlsWatch.png)Referência Master

  ![Auxiliar — girlApple](https://venezianico-astro.vercel.app/material/imagesPrompts/auxiliares/girlApple.jpg)Auxiliar 1 (girlApple)

  ![Auxiliar — Venezianico](https://venezianico-astro.vercel.app/material/imagesPrompts/auxiliares/venezianico.webp)Auxiliar 2 (Venezianico)

  

  Prompt de imagem

  

```
USE THE PROVIDED IMAGE AS THE MASTER REFERENCE AND ABSOLUTE VISUAL SOURCE. THIS IS NOT A LOOSE RECREATION. THIS IS A STRICT VISUAL RECONSTRUCTION TASK. RECREATE THE IMAGE AS IDENTICALLY AS POSSIBLE. DO NOT REDESIGN, REINTERPRET, RESTYLE, MODERNIZE, BEAUTIFY, SIMPLIFY, IMPROVISE, OR INVENT ANYTHING. DO NOT CHANGE THE COMPOSITION, FRAMING, CROP, ASPECT RATIO, LAYOUT, SUBJECT POSITION, CAMERA ANGLE, PERSPECTIVE, DEPTH, LIGHTING DIRECTION, FACIAL VISIBILITY, BODY POSE, ARM POSITIONS, FINGER GESTURE, WARDROBE, JEWELRY, WATCH PLACEMENT, SCALE RELATIONSHIPS, BACKGROUND STRUCTURE, BLUR LEVEL, SHADOWS, HIGHLIGHTS, OR OVERALL CINEMATIC MOOD. THIS MUST LOOK LIKE THE SAME PHOTOGRAPH RECREATED WITH MAXIMUM FIDELITY.

Generate an ultra-realistic cinematic editorial photograph in exact 16:9 horizontal format. The scene is a premium lifestyle / fashion-tech image set in a dark, heavily blurred modern architectural or industrial-looking environment with deep blue-black and charcoal tones. The composition must remain exactly the same: an adult woman occupies mostly the left half and lower-left portion of the frame, while her extended arm, hand and watch occupy the right half. Preserve the large dark negative space in the upper-right and center-right areas. The crop must remain exact, including the top-left cropping of the hair and the lower-left cropping of the torso. Preserve the same visual flow from hair and face edge to collar, sleeve, forearm, watch, and pointing finger.

The subject is an adult woman seen from a three-quarter rear-left angle. Her body is turned away from the camera, with her left shoulder closer to the camera. Her head is turned to the right and slightly downward, looking toward the watch on her extended wrist. Her face must remain only partially visible in side/rear profile. Do not make her face front-facing and do not reveal more of the face than in the reference. Her expression is mostly obscured and her attention is focused on the watch. Her skin tone is warm medium-tan with natural realistic texture and subtle photographic detail.

Her hair is long platinum-blonde / silver, loose, smooth, and slightly wavy, with a subtle side part. Preserve the exact silhouette and flow of the hair, including the way it fills the upper-left side of the frame and is cropped by the top and left borders. The hair must show high-detail strands, with strong warm-white highlights on the lit areas and gray-silver shadow tones elsewhere.

She is wearing an oversized light-blue button-up shirt with very thin dark navy vertical pinstripes. Preserve the exact shirt look: relaxed fit, crisp fabric, visible woven texture, large pointed collar, rolled or pushed-up sleeves, and natural dense folds around the elbow and forearm. The shirt color must remain a cool desaturated blue with navy pinstripes, with bright cool blue-white highlights, medium steel-blue midtones, and deep navy shadows.

She wears a small polished gold hoop earring in the visible ear, and a small metallic piercing detail near the upper ear area. On the wrist/hand in the lower-middle foreground, preserve the thin polished bracelets in warm gold / rose-gold tones, including their delicate minimal design, curved shape, and bright specular reflections.

Her pose and gesture must remain identical. One arm extends almost horizontally from left to right across the lower-middle area of the image. The other hand rises from the lower-middle / lower-center area, closer to the camera, with the index finger extended diagonally upward-right toward the watch. Preserve the exact angle, spacing, and gesture of the pointing finger. Do not alter wrist anatomy, finger count, or hand proportions.

On the extended wrist, preserve the exact position, scale, orientation, and perspective of the analog watch. The watch must remain placed in the right half of the frame, around the lower-right third. It must be a round polished silver metal analog wristwatch with a smooth rounded bezel, slightly domed glossy crystal, ridged crown on the right side, sculpted lugs, and a dark navy / black leather-like strap with a matte to semi-matte finish. The dial must be deep midnight blue with a subtle starry / speckled galaxy-like texture, minimalist and refined, with no numerals, extremely minimal or absent hour markers, a small metallic logo or symbol near the upper dial area, polished silver hour and minute hands, and a very thin central silver seconds hand. The watch must look exactly like the same physical watch from the reference, photographed in the same perspective and light, without changing its proportions, rotation, wrist placement, or scale.

The background must remain a dark, modern, out-of-focus architectural or industrial scene with very low detail due to shallow depth of field. Preserve the overall deep blue-black / charcoal palette and the subtle blurred horizontal structural bands. Preserve the two soft blurred rectangular light shapes toward the middle-right / lower-right background. Do not introduce any new elements, colors, or details. The background must remain strongly defocused and minimal.

The lighting must remain exactly the same: hard directional cinematic light coming from the upper-left / front-left, creating strong warm highlights on the woman’s hair, face edge, forearm, hand, shirt folds, watch case, and jewelry. Shadows must be deep, cool, and high-contrast. Preserve the dramatic warm-vs-cool split, with warm highlights and cool blue-charcoal shadows. Maintain the same premium high-end commercial photographic finish, including restrained saturation, strong contrast, subtle fine grain, realistic hair strands, realistic skin texture, realistic metallic reflections, realistic fabric detail, shallow depth of field, and no CGI appearance.

Technical reconstruction target: exact 16:9 landscape composition, ultra-realistic cinematic editorial photography, natural mild telephoto compression, approximately 70mm full-frame look, shallow depth of field, extremely sharp subject foreground, heavily blurred background, minimal distortion, high-end color grading, cool deep blue-black background, cool blue shirt, warm golden skin highlights, platinum hair with warm highlights, gold jewelry, and overall sophisticated technology-lifestyle campaign aesthetic.

JSON SPECIFICATION TO FOLLOW INSIDE THIS SAME TASK: { "task": "exact_image_reconstruction", "instruction_priority": "maximum_fidelity", "reference_policy": { "use_reference_image": true, "reference_role": "master_reference", "allow_reinterpretation": false, "allow_recomposition": false, "allow_style_change": false, "preserve_exact_layout": true, "preserve_exact_crop": true, "preserve_exact_subject_positions": true, "preserve_exact_camera_angle": true, "preserve_exact_lighting": true, "preserve_exact_depth_of_field": true }, "output": { "aspect_ratio": "16:9", "orientation": "landscape", "style": "ultra-realistic cinematic editorial photography", "quality": "high", "goal": "recreate the same image with no noticeable visual changes" }, "must_preserve": [ "exact 16:9 composition", "exact crop", "exact subject placement", "exact pose", "exact arm direction", "exact finger gesture", "exact watch placement and scale", "exact hair position and silhouette", "exact shirt appearance", "exact dark negative space on the right", "exact background blur structure", "exact lighting direction", "exact cinematic mood" ], "must_not_change": [ "layout", "framing", "camera angle", "perspective", "proportion", "crop", "subject identity", "pose", "watch orientation", "scale relationships", "depth of field", "background composition", "lighting design", "color mood" ] }

NEGATIVE PROMPT: different composition, different framing, different crop, different aspect ratio, centered subject, front-facing portrait, different pose, different arm angle, different hand position, different finger gesture, different watch placement, different watch orientation, smartwatch, different watch design, extra fingers, extra hands, deformed hands, different hair style, different hair color, different shirt color, different shirt stripes, different jewelry, bright background, clean studio background, sharp detailed background, soft flat lighting, weak contrast, illustration, painting, drawing, cartoon, CGI, 3D render, overly retouched skin, beauty retouching, HDR, neon colors, wide-angle distortion.

FINAL RULE: RETURN AN IMAGE THAT MATCHES THE REFERENCE IMAGE AS CLOSELY AS POSSIBLE, WITH NO VISIBLE CHANGES IN COMPOSITION, SCENE DESIGN, SUBJECT PLACEMENT, LIGHTING, OR STYLE.
```

1. 

  Prompt de código

#### Build · #hero

  Hero estática editorial em Astro com fundo único, tipografia sólida e layout alinhado à direita.

  

  

  Prompt de código

  

```
Build the HERO PRODUCT FOLD (`#hero`) as a clean cinematic Astro section.

The previous interactive galaxy/watch composition must NOT be reproduced.

The new hero must use:

* ONE static background image
* background covering the entire hero
* editorial content positioned on the RIGHT side
* simple typography
* solid text colors
* NO text gradients
* NO overlays
* NO darkening layers
* NO canvas
* NO fake 3D
* NO watch tilt
* NO floating watch image
* NO decorative rings
* NO animated nebula
* NO additional visual effects over the background

The background image itself is the complete visual composition.

═══════════════════════════════════════
TECHNOLOGY
═══════════════════════════════════════

Use Astro.

Implement this fold as a reusable `.astro` component.

Conceptual component name:

`HeroProduct.astro`

Do NOT depend on:

* `index.html`
* `style.css`
* `main.js`
* `galaxy.js`
* React
* Vue
* Three.js
* WebGL
* Canvas
* external animation libraries

Prefer:

* Astro markup
* Astro asset handling
* scoped `<style>`
* minimal or zero JavaScript

No JavaScript is necessary unless required by existing project infrastructure.

═══════════════════════════════════════
POSITION
═══════════════════════════════════════

This is the `#hero` fold.

Conceptual page order:

intro cinematic
→ artesanal/parallax section
→ HERO PRODUCT (`#hero`)
→ marquee
→ subsequent content

Do NOT recreate other sections.

Only implement this hero fold.

═══════════════════════════════════════
CORE VISUAL CONCEPT
═══════════════════════════════════════

The hero must be a full-width cinematic section built around a SINGLE background image.

The background image must occupy the entire hero viewport.

The background image should already contain the intended:

* product
* environment
* lighting
* colors
* shadows
* atmospheric treatment
* composition

HTML and CSS must NOT visually modify the background image.

The background itself is the final artwork.

The textual content sits over the composition on the RIGHT side of the viewport.

The text must be positioned only where the supplied background artwork leaves suitable negative space.

═══════════════════════════════════════
BACKGROUND IMAGE
═══════════════════════════════════════

Use the existing hero background image available in the Astro project.

Do NOT hardcode:

* absolute filesystem paths
* `./...`
* `../...`
* `/assets/...`
* development server URLs
* external image URLs when a local asset exists

Resolve the background image using the existing Astro asset architecture.

Possible strategies:

1. local Astro asset import
2. image source passed as a component prop
3. existing project asset mapping

Use whichever strategy matches the current codebase.

Do NOT force a particular directory structure.

Do NOT duplicate or move the image unnecessarily.

═══════════════════════════════════════
BACKGROUND BEHAVIOR
═══════════════════════════════════════

The image must cover the complete hero.

Required visual behavior:

* full width
* minimum full viewport height
* cover behavior
* centered/carefully positioned crop
* no letterboxing
* no repeated image
* no additional background colors visible while image is loaded, except a neutral fallback if technically required

Conceptually:

```css
.hero-section {
  min-height: 100vh;
  min-height: 100dvh;

  background-size: cover;
  background-repeat: no-repeat;
  background-position: center;
}
```

The exact `background-position` may be adjusted according to the actual artwork so that:

* the primary subject remains visible
* the intended negative space remains available on the right
* text does not cover important parts of the product

═══════════════════════════════════════
NO OVERLAY — CRITICAL
═══════════════════════════════════════

There must be NO overlay between the background image and the text.

Do NOT create:

* `.hero-overlay`
* dark layer
* translucent layer
* color wash
* radial vignette
* linear vignette
* transparent black layer
* blue tint
* purple tint
* gradient layer
* glass layer

Do NOT use:

```css
.hero-section::before
.hero-section::after
```

to darken, tint, blur, recolor, mask, or otherwise modify the background.

Do NOT apply:

```css
filter: brightness(...);
filter: contrast(...);
filter: saturate(...);
filter: blur(...);
opacity: ...;
mix-blend-mode: ...;
backdrop-filter: ...;
```

to the background image.

The original background image must remain visually untouched.

═══════════════════════════════════════
NO BACKGROUND GRADIENT
═══════════════════════════════════════

The previous cosmic radial background must be completely removed.

Do NOT use:

```css
background: radial-gradient(...);
background: linear-gradient(...);
```

as the hero background.

Do NOT combine a gradient with the image.

Do NOT use:

```css
background-image:
  linear-gradient(...),
  url(...);
```

or any equivalent technique.

There must be exactly ONE visual background source:

the supplied hero image.

═══════════════════════════════════════
CONTENT POSITION
═══════════════════════════════════════

All editorial content must be positioned on the RIGHT side of the hero.

Desktop layout concept:

```text
┌─────────────────────────────────────────────────────────────┐
│                                                             │
│                                     EDITORIAL CONTENT       │
│                                     TITLE                   │
│                                     DESCRIPTION             │
│                                     BUTTONS                 │
│                                     SPECS                   │
│                                                             │
│            BACKGROUND IMAGE                                 │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

The content container should occupy approximately the right half of the viewport.

Suggested desktop structure:

* container max-width: approximately 1600px
* horizontal padding: responsive
* content aligned toward the right
* content width approximately 420–560px
* vertically centered or slightly below center depending on artwork

Use CSS Grid or Flexbox.

Prefer a simple layout such as:

```css
.hero-container {
  width: 100%;
  min-height: inherit;
  display: flex;
  align-items: center;
  justify-content: flex-end;
}
```

with the editorial block constrained in width.

═══════════════════════════════════════
CONTENT
═══════════════════════════════════════

Use:

```html
<h1 class="hero-title">
  <span>VENEZIANICO</span>
  <span>REDENTORE</span>
</h1>

<p class="hero-description">
  Um tributo à beleza mística do céu veneziano. O dial em autêntico vidro de Aventurina capta o
  brilho eterno das estrelas, unindo o requinte da lapidação artesanal ao coração mecânico do
  calibre Seiko NH35A.
</p>

<div class="hero-actions">
  <a href="#adquirir" class="btn-solid" id="btnHeroReserve">
    Reservar Edição
  </a>

  <a
    href="#especificacoes-detalhadas"
    class="btn-outline"
    id="btnHeroSpecs"
  >
    Especificações
  </a>
</div>

<div class="specs-bar">
  <div class="spec-item">
    <span class="spec-value">Seiko NH35A</span>
    <span class="spec-label">Calibre</span>
  </div>

  <div class="spec-item">
    <span class="spec-value">Cristal Safira</span>
    <span class="spec-label">Vidro</span>
  </div>

  <div class="spec-item">
    <span class="spec-value">Aço 316L</span>
    <span class="spec-label">Caixa</span>
  </div>
</div>
```

═══════════════════════════════════════
TITLE
═══════════════════════════════════════

The title remains split into two lines:

VENEZIANICO
REDENTORE

However:

DO NOT use gradient text.

Remove:

```css
.gradient-text
```

and any equivalent gradient-text implementation.

Do NOT use:

```css
background: linear-gradient(...);
background-clip: text;
-webkit-background-clip: text;
-webkit-text-fill-color: transparent;
```

The text must use a SOLID color.

For example:

```css
.hero-title {
  color: #ffffff;
}
```

If the supplied background requires a different solid text color for readability, use a single solid color consistent with the visual identity.

Do NOT dynamically tint the text according to the background.

═══════════════════════════════════════
TYPOGRAPHY
═══════════════════════════════════════

Suggested desktop typography:

Hero title:

* font-size: `clamp(44px, 5vw, 80px)`
* line-height: approximately `1.02`
* font-weight: 500–700
* letter-spacing: subtle
* solid color only

Title spans:

```css
.hero-title span {
  display: block;
}
```

Description:

* approximately 14–16px
* line-height around 1.7
* max-width approximately 480px
* solid secondary text color
* readable but visually subordinate to title

Do NOT apply gradient, blend mode, mask, glowing text, or animated text color.

═══════════════════════════════════════
BUTTONS
═══════════════════════════════════════

Keep:

* primary solid button
* secondary outline button

Primary:

* solid light background
* dark text
* clean rectangular design
* restrained hover

Secondary:

* transparent background
* simple solid border
* solid text

Hover effects may use:

* small translateY
* subtle background-color change
* subtle border-color change

Do NOT use:

* glow
* animated gradient
* glassmorphism
* blur
* neon shadow
* animated border
* shine sweep

Keep interaction refined and minimal.

═══════════════════════════════════════
SPECS BAR
═══════════════════════════════════════

Keep the three product specifications:

1. Seiko NH35A — Calibre
2. Cristal Safira — Vidro
3. Aço 316L — Caixa

Desktop:

* horizontal layout
* three columns/items
* subtle top separator
* generous spacing

The separator must be a simple solid/translucent border.

Do NOT use gradient borders.

═══════════════════════════════════════
REMOVE THE PREVIOUS VISUAL STAGE
═══════════════════════════════════════

Completely DELETE the previous right-side product stage.

Do NOT render:

```text
.hero-visual-right
.visual-backdrop
.ring
.ring-outer
.ring-inner
.ring-core-glow
.watch-display-wrapper
.watch-image-container
.watch-image
```

The product is now part of the BACKGROUND IMAGE itself.

There must NOT be a separate `<img>` of the watch floating over the background.

═══════════════════════════════════════
REMOVE GALAXY CANVAS
═══════════════════════════════════════

Completely remove:

```html
<canvas id="space-canvas"></canvas>
```

Do NOT implement `galaxy.js`.

Do NOT generate stars through JavaScript.

Do NOT generate particles.

Do NOT generate a procedural galaxy.

Do NOT use Canvas.

Do NOT use WebGL.

Do NOT use Three.js.

All visual environment details must already exist in the hero background image.

═══════════════════════════════════════
REMOVE NEBULAS
═══════════════════════════════════════

Completely remove:

```text
.nebula-purple
.nebula-blue
```

and any equivalent decorative layers.

Do NOT use:

* blurred circles
* glowing blobs
* CSS nebula
* ambient radial glow
* animated background lights

The background image is responsible for all atmosphere.

═══════════════════════════════════════
REMOVE RINGS
═══════════════════════════════════════

Completely remove:

* outer ring
* inner ring
* dotted ring
* dashed ring
* rotating ring
* core glow

Do NOT recreate these effects elsewhere.

No rotating geometric decorations should exist behind the product.

═══════════════════════════════════════
REMOVE WATCH TILT
═══════════════════════════════════════

Completely remove the previous mouse interaction.

Do NOT implement:

```text
mousemove watch tilt
rotateX
rotateY
translate3d mouse response
perspective tilt
lerp
targetRotateX
targetRotateY
targetTranslateX
targetTranslateY
```

The hero must NOT react to mouse position.

No fake 3D interaction is needed.

═══════════════════════════════════════
REMOVE LEVITATION
═══════════════════════════════════════

Do NOT use:

```css
animation: levitateWatch ...
```

or any equivalent floating animation.

There is no independent watch image to animate.

The background remains static.

═══════════════════════════════════════
REMOVE VISUAL MOTION
═══════════════════════════════════════

The hero background should remain visually stable.

Do NOT automatically add:

* parallax
* background zoom
* background pan
* floating
* mouse tracking
* perspective shift
* continuous scaling
* Ken Burns effect
* animated background position

This section is intentionally simple and editorial.

═══════════════════════════════════════
ASTRO MARKUP CONCEPT
═══════════════════════════════════════

The rendered Astro component should remain conceptually simple:

```astro
<section id="hero" class="hero-section">
  <div class="hero-container">
    <div class="hero-content">
      <h1 class="hero-title">
        <span>VENEZIANICO</span>
        <span>REDENTORE</span>
      </h1>

      <p class="hero-description">
        Um tributo à beleza mística do céu veneziano. O dial em autêntico vidro de Aventurina capta o
        brilho eterno das estrelas, unindo o requinte da lapidação artesanal ao coração mecânico do
        calibre Seiko NH35A.
      </p>

      <div class="hero-actions">
        <a href="#adquirir" class="btn-solid" id="btnHeroReserve">
          Reservar Edição
        </a>

        <a
          href="#especificacoes-detalhadas"
          class="btn-outline"
          id="btnHeroSpecs"
        >
          Especificações
        </a>
      </div>

      <div class="specs-bar">
        ...
      </div>
    </div>
  </div>
</section>
```

Keep the DOM minimal.

═══════════════════════════════════════
BACKGROUND ASSET IN ASTRO
═══════════════════════════════════════

Resolve the background using Astro rather than a hardcoded path.

The implementation may conceptually use:

```astro
---
const { backgroundImage } = Astro.props;
---
```

or an Astro local asset import following the existing project architecture.

If using a component prop, it may be bound through a CSS custom property or an Astro-compatible inline style.

Conceptually:

```astro
<section
  id="hero"
  class="hero-section"
  style={`--hero-background: url("${resolvedBackgroundSource}")`}
>
```

and:

```css
.hero-section {
  background-image: var(--hero-background);
}
```

The exact asset resolution mechanism must follow the real project.

Do NOT literally use placeholder paths.

═══════════════════════════════════════
DESKTOP LAYOUT
═══════════════════════════════════════

Suggested desktop behavior:

```text
width: 100%
min-height: 100vh / 100dvh

content:
  right aligned

max content width:
  approximately 480–560px

page padding:
  approximately 48–80px depending on viewport
```

The content must not be flush against the screen edge.

Maintain generous right padding.

Example conceptual distribution:

```text
LEFT / CENTER
background artwork / product

RIGHT ~35–45%
editorial content
```

Do NOT create a visible two-column card.

The background remains continuous behind the entire hero.

═══════════════════════════════════════
RESPONSIVE — TABLET
═══════════════════════════════════════

On medium-width screens:

* retain full-background image
* reduce horizontal padding
* allow editorial content width around 420–480px
* keep content primarily right aligned while space allows
* adjust background-position if necessary to preserve subject visibility

Do NOT add an overlay for readability.

If the artwork does not support text in a specific crop, adjust:

* background-position
* content width
* content placement

rather than adding a dark layer.

═══════════════════════════════════════
RESPONSIVE — MOBILE
═══════════════════════════════════════

On narrow screens:

* hero remains full-width
* background remains `cover`
* content may occupy more horizontal width
* horizontal padding approximately 20–24px
* buttons may stack vertically
* specs may wrap or stack if required
* title scales using `clamp()`

The editorial content may move toward the bottom-right or lower portion of the composition when necessary for readability.

Prefer adjusting composition positioning instead of adding overlays.

Do NOT introduce a mobile-specific gradient behind the text.

Do NOT add a mobile darkening layer.

═══════════════════════════════════════
READABILITY RULE
═══════════════════════════════════════

Text readability must be achieved through:

1. correct artwork composition
2. correct background positioning
3. suitable solid text color
4. text placement in negative space
5. restrained text-shadow only if absolutely necessary

Prefer NO text-shadow.

If a minimal text-shadow is genuinely required, it must remain extremely subtle and must NOT behave like a glow.

Do NOT solve readability by adding:

* overlay
* gradient
* backdrop blur
* translucent panel
* dark rectangle behind content

═══════════════════════════════════════
REMOVE OLD JAVASCRIPT
═══════════════════════════════════════

The following old behavior is no longer required:

* galaxy star generation
* DPR canvas resize
* star perspective projection
* depth sorting
* star twinkle
* flare rendering
* mouse galaxy inertia
* hero IntersectionObserver for canvas animation
* watch mouse tilt
* watch transform interpolation
* mouseleave transform reset

Do NOT create replacement JavaScript unless necessary.

The hero should preferably require ZERO client-side JavaScript.

═══════════════════════════════════════
DO NOT ADD
═══════════════════════════════════════

Absolutely do NOT add:

* canvas
* procedural stars
* separate watch PNG
* fake 3D watch
* perspective watch
* watch hover tilt
* floating watch
* rings
* orbit lines
* nebula
* particles
* gradient text
* gradient backgrounds
* background overlay
* text overlay panel
* vignette
* dark layer
* glassmorphism
* backdrop blur
* glow behind text
* mouse-follow effect
* scroll parallax
* animated hero background
* automatic zoom
* WebGL
* Three.js

═══════════════════════════════════════
ACCEPTANCE CHECKLIST
═══════════════════════════════════════

[ ] Astro `.astro` component

[ ] Only the `#hero` fold is implemented

[ ] One static background image covers the entire hero

[ ] Background image uses `cover`

[ ] Minimum height is 100vh / 100dvh

[ ] Existing Astro asset architecture is respected

[ ] No hardcoded asset paths

[ ] No galaxy canvas

[ ] No `galaxy.js`

[ ] No stars generated through JavaScript

[ ] No nebula elements

[ ] No decorative rings

[ ] No separate watch PNG

[ ] No fake 3D product stage

[ ] No watch tilt

[ ] No mouse tracking

[ ] No levitation

[ ] No WebGL

[ ] No Three.js

[ ] No overlay

[ ] No vignette

[ ] No darkening layer

[ ] No background gradient

[ ] No gradient combined with the background image

[ ] Editorial content positioned on the RIGHT

[ ] Title uses solid text colors

[ ] REDENTORE does NOT use gradient text

[ ] Description remains readable

[ ] Primary and secondary buttons retained

[ ] Product specs retained

[ ] Buttons remain visually simple

[ ] Responsive layout preserved

[ ] Mobile does NOT introduce an overlay or gradient

[ ] Background artwork remains visually untouched

═══════════════════════════════════════
FINAL VISUAL HIERARCHY
═══════════════════════════════════════

The final rendered hero should conceptually be:

BACKGROUND IMAGE
│
└── RIGHT-SIDE EDITORIAL CONTENT
├── title
├── description
├── actions
└── specifications

NOT:

BACKGROUND
├── canvas
├── nebulas
├── rings
├── independent watch image
├── overlays
└── text

The supplied background image is the complete visual artwork.

Keep the implementation restrained, component-based, editorial, static, and focused on the background artwork plus the right-side product content.
```

Materiais · Aula 6

# Marquee, Vídeo, Specs, Galeria & Footer

As sections finais do site, o footer e a auditoria de design system.Section

## Section 4 — Marquee

Faixa após o hero: ticker “The Renaissance of Watchmaking” (.section-full + .scrolling-text).

![Preview — markee](https://venezianico-astro.vercel.app/material/sections/markee.png)Preview da section

### Prompt de build

1. 

  Prompt de código

#### Build · marquee

  Loop CSS 30s com gradiente metálico prata.

  

  

  Prompt de código

  

```
Build the BRAND MARQUEE FOLD exactly like index.html + style.css so any AI reproduces the same ticker band.

═══════════════════════════════════════
ROLE
═══════════════════════════════════════
- Appears immediately AFTER #hero
- Appears immediately BEFORE .video-section
- Pure black full-bleed band with infinite metallic typography
- CSS-only motion (no JS)

═══════════════════════════════════════
EXACT HTML
═══════════════════════════════════════
<div class="section section-blends section-full">
  <div class="scrolling-text scrolling-text--scroll">
    <div class="scrolling-text__wrapper">
      <span class="scrolling-text__text heading"><span class="text-gradient">The Renaissance of Watchmaking</span></span>
      <span class="scrolling-text__text heading motion-reduce:hidden" aria-hidden="true"><span class="text-gradient">The Renaissance of Watchmaking</span></span>
      <span class="scrolling-text__text heading motion-reduce:hidden" aria-hidden="true"><span class="text-gradient">The Renaissance of Watchmaking</span></span>
      <span class="scrolling-text__text heading motion-reduce:hidden" aria-hidden="true"><span class="text-gradient">The Renaissance of Watchmaking</span></span>
      <span class="scrolling-text__text heading motion-reduce:hidden" aria-hidden="true"><span class="text-gradient">The Renaissance of Watchmaking</span></span>
      <span class="scrolling-text__text heading motion-reduce:hidden" aria-hidden="true"><span class="text-gradient">The Renaissance of Watchmaking</span></span>
      <span class="scrolling-text__text heading motion-reduce:hidden" aria-hidden="true"><span class="text-gradient">The Renaissance of Watchmaking</span></span>
      <span class="scrolling-text__text heading motion-reduce:hidden" aria-hidden="true"><span class="text-gradient">The Renaissance of Watchmaking</span></span>
      <span class="scrolling-text__text heading motion-reduce:hidden" aria-hidden="true"><span class="text-gradient">The Renaissance of Watchmaking</span></span>
      <span class="scrolling-text__text heading motion-reduce:hidden" aria-hidden="true"><span class="text-gradient">The Renaissance of Watchmaking</span></span>
    </div>
  </div>
</div>

RULES
- Exact English phrase: The Renaissance of Watchmaking
- First span is the accessible one (no aria-hidden)
- Remaining duplicates: class includes motion-reduce:hidden + aria-hidden="true"
- Need enough duplicates so translate3d(-50%) loops seamlessly (site uses 10 total)

═══════════════════════════════════════
CSS (implement exactly)
═══════════════════════════════════════
.section-full {
  width: 100%;
  overflow: hidden;
  background-color: #000000;
}

.scrolling-text {
  overflow: hidden;
  white-space: nowrap;
  padding: 48px 0;
  display: flex;
  align-items: center;
  border-top: 1px solid rgba(255, 255, 255, 0.05);
  border-bottom: 1px solid rgba(255, 255, 255, 0.05);
}

.scrolling-text__wrapper {
  display: flex;
  white-space: nowrap;
  animation: marquee 30s linear infinite;
  min-width: max-content;
}

.scrolling-text__text {
  font-family: var(--font-display); /* EB Garamond */
  font-style: italic;
  font-size: 4.5rem;
  font-weight: 500;
  text-transform: uppercase;
  letter-spacing: -0.01em;
  padding: 0 40px;
  display: inline-block;
  flex-shrink: 0;
}

.text-gradient {
  background: linear-gradient(46deg, #8a8f9b 0%, #d1d5db 25%, #ffffff 50%, #d1d5db 75%, #8a8f9b 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

@keyframes marquee {
  0% { transform: translate3d(0, 0, 0); }
  100% { transform: translate3d(-50%, 0, 0); }
}

@media (max-width: 768px) {
  .scrolling-text__text { font-size: 3rem; padding: 0 24px; }
  .scrolling-text { padding: 32px 0; }
}

═══════════════════════════════════════
ACCEPTANCE
═══════════════════════════════════════
[ ] Black band with hairline top/bottom
[ ] Silver metallic italic uppercase ticker
[ ] Smooth infinite 30s linear loop
[ ] No JS; no cards; no extra headlines
[ ] Sits between hero and ambient video
```

Section

## Section 5 — Vídeo ambiente

Section .video-section: faixa looping 380px entre o marquee e as specs.

![Preview — Vídeo ambiente](https://venezianico-astro.vercel.app/material/sections/video-ambiente.png)Preview da section

### Prompt de build

1. 

  Prompt de código

#### Build · .video-section

  Vídeo CDN Venezianico + vinheta. Diferente da intro (aqui tem loop).

  

  

  Prompt de código

  

```
Build the AMBIENT CINEMATIC VIDEO BAND exactly like index.html + style.css.

═══════════════════════════════════════
ROLE
═══════════════════════════════════════
- Full-bleed horizontal film strip (NOT full viewport)
- Between marquee and #especificacoes-detalhadas
- Mood / brand atmosphere — no captions

═══════════════════════════════════════
EXACT HTML
═══════════════════════════════════════
<section class="video-section section-full">
  <div class="video-container">
    <video autoplay muted loop playsinline class="ambient-video">
      <source src="https://www.venezianico.com/cdn/shop/videos/c/vp/d29ffd2495954c18b178f4d6f4a6a871/d29ffd2495954c18b178f4d6f4a6a871.HD-1080p-7.2Mbps-41535125.mp4?v=0" type="video/mp4">
      Seu navegador não suporta a reprodução de vídeos.
    </video>
    <div class="video-overlay" aria-hidden="true"></div>
  </div>
</section>

DIFF vs INTRO VIDEO
- Intro (#introVideo): NO loop, decelerates, freezes, 100vh, local asset
- Ambient: HAS loop, continuous, 380px tall, remote CDN URL, class ambient-video (no required id)

═══════════════════════════════════════
CSS (exact)
═══════════════════════════════════════
.video-section {
  width: 100%;
  height: 380px;
  overflow: hidden;
  position: relative;
  border-top: 1px solid rgba(255, 255, 255, 0.05);
  border-bottom: 1px solid rgba(255, 255, 255, 0.05);
  background-color: #000000;
}

.video-container { width: 100%; height: 100%; position: relative; }

.ambient-video {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}

.video-overlay {
  position: absolute;
  inset: 0;
  background: linear-gradient(to bottom, rgba(4,2,8,0.4) 0%, transparent 50%, rgba(4,2,8,0.4) 100%);
  pointer-events: none;
}

@media (max-width: 768px) {
  .video-section { height: 240px; }
}

═══════════════════════════════════════
ACCEPTANCE
═══════════════════════════════════════
[ ] 380px (240 mobile) looping cover video
[ ] Matching top/bottom vignette gradient
[ ] Hairline borders rgba(255,255,255,.05)
[ ] No text, no controls UI, no pause button chrome
[ ] Correct order: marquee → this → specs
```

Section

## Section 6 — Especificações

Section #especificacoes-detalhadas — ficha técnica preta com 10 linhas.

![Preview — especificaçoes](https://venezianico-astro.vercel.app/material/sections/especificacoes.png)Preview da section

### Prompt de build

1. 

  Prompt de código

#### Build · #especificacoes-detalhadas

  Lista editorial centralizada com copy PT-BR exata.

  

  

  Prompt de código

  

```
Build the TECHNICAL SPECIFICATIONS FOLD exactly like index.html + style.css.

═══════════════════════════════════════
ROLE
═══════════════════════════════════════
- All-black editorial ficha técnica
- Anchor target of hero button #btnHeroSpecs → href="#especificacoes-detalhadas"
- Centered list only (no right-side product image in the live markup)

═══════════════════════════════════════
EXACT HTML + COPY (do not paraphrase)
═══════════════════════════════════════
<section class="specs-section" id="especificacoes-detalhadas">
  <div class="specs-container">
    <div class="specs-grid">
      <div class="specs-info">
        <div class="specs-badge">Especificações</div>
        <h2 class="specs-title">Redentore Avventurina 40</h2>
        <p class="specs-subtitle">Ref. 1221550 — Ficha Técnica Detalhada</p>

        <div class="specs-list">
          <div class="specs-row"><span class="specs-label">Movimento</span><span class="specs-value">Automático Seiko NH35A</span></div>
          <div class="specs-row"><span class="specs-label">Material da Caixa</span><span class="specs-value">Aço inoxidável 316L</span></div>
          <div class="specs-row"><span class="specs-label">Dimensões</span><span class="specs-value">40 mm de diâmetro, 46,7 mm de ponta a ponta</span></div>
          <div class="specs-row"><span class="specs-label">Espessura</span><span class="specs-value">11 mm</span></div>
          <div class="specs-row"><span class="specs-label">Mostrador</span><span class="specs-value">Vidro aventurina com efeito cintilante</span></div>
          <div class="specs-row"><span class="specs-label">Cristal</span><span class="specs-value">Safira com revestimento antirreflexo</span></div>
          <div class="specs-row"><span class="specs-label">Luneta</span><span class="specs-value">Aço inoxidável 316L</span></div>
          <div class="specs-row"><span class="specs-label">Case Back</span><span class="specs-value">Fechado em aço</span></div>
          <div class="specs-row"><span class="specs-label">Resistência à Água</span><span class="specs-value">5 ATM (50 metros)</span></div>
          <div class="specs-row"><span class="specs-label">Pulseira</span><span class="specs-value">Couro legítimo, fabricado na Itália</span></div>
        </div>
      </div>
    </div>
  </div>
</section>

═══════════════════════════════════════
CSS (exact)
═══════════════════════════════════════
.specs-section { background:#000; color:#fff; padding:140px 0; position:relative; z-index:6; }
.specs-container { width:100%; max-width:var(--max-width); margin:0 auto; padding:0 60px; }
.specs-grid { display:block; }
.specs-info { display:flex; flex-direction:column; align-items:center; max-width:800px; margin:0 auto; }
.specs-badge { font-size:11px; font-weight:600; letter-spacing:0.25em; text-transform:uppercase; color:var(--lavender); margin-bottom:16px; }
.specs-title { font-family:var(--font-display); font-size:clamp(28px,4vw,44px); font-weight:500; color:var(--white); text-align:center; }
.specs-subtitle { color:rgba(255,255,255,.5); text-align:center; margin: 8px 0 40px; font-size:14px; }
.specs-list { width:100%; }
.specs-row {
  display:flex; justify-content:space-between; align-items:baseline;
  padding:20px 0; border-bottom:1px solid rgba(255,255,255,.08);
  transition: border-color .3s ease;
}
.specs-row:hover { border-color: rgba(0,85,255,.4); }
.specs-label { font-size:13px; font-weight:500; color:rgba(255,255,255,.5); text-transform:uppercase; letter-spacing:.1em; }
.specs-value { font-size:15px; font-weight:400; color:var(--white); text-align:right; max-width:60%; letter-spacing:.01em; }

@media (max-width:1024px) { .specs-section { padding:100px 0; } }
@media (max-width:580px) {
  .specs-container { padding:0 24px; }
  .specs-row { flex-direction:column; align-items:flex-start; gap:8px; padding:16px 0; }
  .specs-value { text-align:left; max-width:100%; font-size:14px; }
}

═══════════════════════════════════════
ACCEPTANCE
═══════════════════════════════════════
[ ] 10 rows exact PT-BR copy
[ ] Centered max-width 800px on #000
[ ] Hover turns hairline blue
[ ] id matches hero CTA hash
[ ] No invented extra columns/images in markup
```

Section

## Section 7 — Galeria

Última section do <main>: .gallery-section com 4 tiles quadrados.

![Preview — galeria](https://venezianico-astro.vercel.app/material/sections/galeria.png)Preview da section

### Prompt de build

1. 

  Prompt de código

#### Build · .gallery-section

  Grid 4→2→1 com zoom 1.05 no hover.

  

  

  Prompt de código

  

```
Build the EDITORIAL LOOKBOOK GALLERY exactly like index.html + style.css.

═══════════════════════════════════════
ROLE
═══════════════════════════════════════
- Last fold inside <main>
- After specs, before footer
- No heading — pure 4-up square lookbook

═══════════════════════════════════════
EXACT HTML
═══════════════════════════════════════
<section class="gallery-section">
  <div class="gallery-container">
    <div class="gallery-grid">
      <div class="gallery-item">
        <img src="https://www.venezianico.com/cdn/shop/files/1_1_debcd7a2-a7e1-41ba-b281-01d900779939.webp?v=1737741775&width=900" alt="Venezianico Avventurina Detail View" loading="lazy">
      </div>
      <div class="gallery-item">
        <img src="https://www.venezianico.com/cdn/shop/files/1_12.png?v=1738139403&width=1400" alt="Venezianico Redentore Dial Craft" loading="lazy">
      </div>
      <div class="gallery-item">
        <img src="https://www.venezianico.com/cdn/shop/files/1_13.png?v=1707319034&width=1400" alt="Venezianico Engraved Caseback" loading="lazy">
      </div>
      <div class="gallery-item">
        <img src="https://www.venezianico.com/cdn/shop/files/1_1_4be53788-d56c-452f-b01c-367d36f278b3.png?v=1738139403&width=1400" alt="Venezianico Redentore Presentation" loading="lazy">
      </div>
    </div>
  </div>
</section>

Use these exact CDN URLs and alts (or local mirrors with identical crops).

═══════════════════════════════════════
CSS (exact)
═══════════════════════════════════════
.gallery-section {
  background-color: #000000;
  padding: 80px 0;
  border-top: 1px solid rgba(255, 255, 255, 0.05);
}
.gallery-container {
  width: 100%;
  max-width: var(--max-width);
  margin: 0 auto;
  padding: 0 80px;
}
.gallery-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 32px;
}
.gallery-item {
  overflow: hidden;
  position: relative;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.5);
  background-color: #0c0916;
  aspect-ratio: 1 / 1;
}
.gallery-item img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  transition: transform 0.8s var(--ease-out);
}
.gallery-item:hover img { transform: scale(1.05); }

@media (max-width: 1024px) {
  .gallery-container { padding: 0 40px; }
  .gallery-grid { grid-template-columns: repeat(2, 1fr); gap: 24px; }
}
@media (max-width: 768px) {
  .gallery-grid { grid-template-columns: 1fr; gap: 20px; }
  .gallery-section { padding: 48px 0; }
}

═══════════════════════════════════════
ACCEPTANCE
═══════════════════════════════════════
[ ] 4 perfect squares, 4-col → 2-col → 1-col
[ ] Slow 1.05 zoom using --ease-out over 0.8s
[ ] bg tile #0c0916 under images
[ ] loading="lazy" on all imgs
[ ] No captions/cards/badges over images
```

Component

## Footer

Componente global footer#contato — fora do <main>. Inclui newsletter, links e socials.

![Preview — footer](https://venezianico-astro.vercel.app/material/sections/footer.png)Preview da section

### Prompt de build

1. 

  Prompt de código

#### Build · #contato

  Footer 5 colunas + floating label + scripts galaxy.js / main.js.

  

  

  Prompt de código

  

```
Build the SITE FOOTER exactly like index.html + style.css.

═══════════════════════════════════════
ROLE
═══════════════════════════════════════
- Outside </main>
- id="contato" is the Retailers / contact jump target from header
- After footer load scripts: galaxy.js then main.js (defer)

═══════════════════════════════════════
EXACT HTML STRUCTURE + COPY
═══════════════════════════════════════
<footer class="site-footer" id="contato">
  <div class="footer-container">
    <div class="footer-grid">

      <div class="footer-col newsletter-col">
        <a href="#" class="footer-logo">VENEZIANICO</a>
        <p class="newsletter-text">Inscreva-se para receber novas histórias e ofertas exclusivas.</p>
        <form class="newsletter-form" onsubmit="event.preventDefault();">
          <div class="form-control">
            <input type="email" placeholder=" " aria-label="E-mail" required class="newsletter-input" id="footer-email">
            <label class="floating-label" for="footer-email">E-mail</label>
            <button type="submit" class="newsletter-btn" aria-label="Inscrever-se">
              <svg class="arrow-icon" viewBox="0 0 5 8" width="5" height="8" fill="none" stroke="currentColor" stroke-width="1.5">
                <path d="m.75 7 3-3-3-3" stroke-linecap="round" stroke-linejoin="round"/>
              </svg>
            </button>
          </div>
        </form>
      </div>

      <div class="footer-col">
        <h4 class="footer-title">Nosso Mundo</h4>
        <ul class="footer-links">
          <li><a href="#">Nossa História</a></li>
          <li><a href="#">Edições Limitadas</a></li>
          <li><a href="#">Diário</a></li>
          <li><a href="#">Inspiração</a></li>
          <li><a href="#">Valores</a></li>
        </ul>
      </div>

      <div class="footer-col">
        <h4 class="footer-title">Coleções</h4>
        <ul class="footer-links">
          <li><a href="#">Todos os Relógios</a></li>
          <li><a href="#">Redentore</a></li>
          <li><a href="#">Arsenale</a></li>
          <li><a href="#">Nereide</a></li>
          <li><a href="#">Bucintoro</a></li>
        </ul>
      </div>

      <div class="footer-col">
        <h4 class="footer-title">Suporte</h4>
        <ul class="footer-links">
          <li><a href="#">Contato</a></li>
          <li><a href="#">FAQ</a></li>
          <li><a href="#">Lojas</a></li>
          <li><a href="#">Guia do Proprietário</a></li>
          <li><a href="#">Modelos Antigos</a></li>
        </ul>
      </div>

      <div class="footer-col">
        <h4 class="footer-title">Informações</h4>
        <ul class="footer-links">
          <li><a href="#">Política de Privacidade</a></li>
          <li><a href="#">Política de Cookies</a></li>
          <li><a href="#">Termos e Condições</a></li>
          <li><a href="#">Política de Pré-Venda</a></li>
          <li><a href="#">Anti-Falsificação</a></li>
        </ul>
      </div>

    </div>

    <div class="footer-bottom">
      <div class="footer-aside-left">
        <p class="copyright">© 2026 Venezianico S.r.l. Todos os direitos reservados. Ref. 1221550.</p>
      </div>
      <div class="footer-aside-right">
        <div class="social-media">
          <!-- Facebook / X / Instagram SVGs with paths from index.html -->
          <a href="https://www.facebook.com/Venezianico/" target="_blank" rel="noopener" aria-label="Facebook">…</a>
          <a href="https://x.com/venezianico" target="_blank" rel="noopener" aria-label="X (Twitter)">…</a>
          <a href="https://www.instagram.com/venezianico/" target="_blank" rel="noopener" aria-label="Instagram">…</a>
        </div>
      </div>
    </div>
  </div>
</footer>

<script src="galaxy.js" defer></script>
<script src="main.js" defer></script>

Copy SVG path data from the real index.html for Facebook, X, Instagram (fill="currentColor", 20×20, viewBox 0 0 24 24, class="social-icon").

═══════════════════════════════════════
CSS (exact)
═══════════════════════════════════════
.site-footer { background:#000; color:var(--white); padding:100px 0 40px; border-top:1px solid rgba(255,255,255,.05); z-index:6; }
.footer-container { max-width:var(--max-width); margin:0 auto; padding:0 60px; }
.footer-grid { display:grid; grid-template-columns:1.5fr 1fr 1fr 1fr 1fr; gap:40px; margin-bottom:80px; }
.footer-logo { font-family:var(--font-display); font-style:normal; font-size:24px; font-weight:600; letter-spacing:.15em; margin-bottom:24px; display:inline-block; }
.footer-title { font-family:var(--font-body); font-size:13px; font-weight:700; text-transform:uppercase; letter-spacing:.1em; margin-bottom:24px; }
.footer-links { list-style:none; display:flex; flex-direction:column; gap:12px; }
.footer-links a { color:rgba(255,255,255,.4); font-size:13px; transition:color .3s ease; }
.footer-links a:hover { color:var(--white); }
.newsletter-text { font-size:13px; line-height:1.6; color:rgba(255,255,255,.5); margin-bottom:20px; }

.newsletter-col .form-control { position:relative; display:flex; width:100%; }
.newsletter-col .newsletter-input {
  width:100%; background:transparent; border:none; border-bottom:1px solid rgba(255,255,255,.15);
  color:var(--white); font-family:var(--font-body); font-size:14px; padding:10px 32px 10px 0; outline:none;
  transition:border-color .3s ease;
}
.newsletter-col .newsletter-input:focus { border-color:var(--white); }
.newsletter-col .floating-label {
  position:absolute; left:0; top:10px; font-size:13px; color:rgba(255,255,255,.4);
  pointer-events:none; transition:all .25s ease; text-transform:uppercase; letter-spacing:.05em;
}
.newsletter-col .newsletter-input:focus ~ .floating-label,
.newsletter-col .newsletter-input:not(:placeholder-shown) ~ .floating-label {
  top:-12px; font-size:10px; color:var(--white);
}
/* CRITICAL: placeholder must be a single space " " for :placeholder-shown */
.newsletter-col .newsletter-btn {
  position:absolute; right:0; top:50%; transform:translateY(-50%);
  background:transparent; border:none; color:var(--white); padding:8px;
  transition:color .3s ease, transform .3s ease;
}
.newsletter-col .newsletter-btn:hover { color:var(--lavender); transform:translateY(-50%) translateX(2px); }
.newsletter-col .arrow-icon { width:10px; height:10px; display:block; }

.footer-bottom { display:flex; justify-content:space-between; align-items:center; padding-top:40px; border-top:1px solid rgba(255,255,255,.05); }
.copyright { font-size:13px; color:rgba(255,255,255,.3); }
.social-media { display:flex; gap:16px; }
.social-icon { color:rgba(255,255,255,.4); transition:color .3s ease, transform .3s ease; display:block; }
.social-icon:hover { color:var(--white); transform:scale(1.1); }

@media (max-width:1024px) {
  .site-footer { padding:80px 0 30px; }
  .footer-grid { grid-template-columns:1fr 1fr; gap:48px; }
  .newsletter-col { grid-column: span 2; }
  .footer-bottom { flex-direction:column; gap:24px; text-align:center; }
}
@media (max-width:580px) {
  .footer-container { padding:0 24px; }
  .footer-grid { grid-template-columns:1fr; gap:40px; }
  .newsletter-col { grid-column: span 1; }
}

═══════════════════════════════════════
ACCEPTANCE
═══════════════════════════════════════
[ ] 5-col desktop / 2-col tablet / 1-col mobile
[ ] Floating label rises on focus/fill
[ ] Social scale 1.1 hover
[ ] Copyright year 2026 + Ref. 1221550
[ ] Scripts deferred after footer in correct order
```

Extra

## Auditoria Design System

Não é uma section do site — prompt final de compliance contra design-system.html + style.css.

### Prompt de auditoria

1. 

  Prompt de código

#### Audit & fix · design-system.html

  Rode por último. Patches só onde houver drift.

  

  

  Prompt de código

  

```
Audit and adjust the ENTIRE page so it complies with the live Design System in design-system.html and the real implementation in style.css (+ index.html, galaxy.js, main.js).

Goal: any remaining drift from the production look is removed. Do not invent a new visual language. Surgical fixes only.

═══════════════════════════════════════
SOURCE OF TRUTH (priority)
═══════════════════════════════════════
1) design-system.html — documented type roles, swatches, component states, motion gallery
2) style.css — actual :root tokens and selectors
3) index.html — DOM order, copy, IDs
4) galaxy.js / main.js — scroll/canvas/tilt behaviors listed by the DS

IGNORE
- All `.ds-*` documentation chrome (not product UI)
- Cinzel/Inter if present in a <head> preload — product fonts are EB Garamond + Montserrat from style.css @import

═══════════════════════════════════════
PAGE ORDER TO VERIFY
═══════════════════════════════════════
header#siteHeader → nav#mobileMenu →
main:
  #intro → #artesanal → #hero → marquee div → .video-section → #especificacoes-detalhadas → .gallery-section
→ footer#contato → galaxy.js → main.js

═══════════════════════════════════════
TOKENS THAT MUST MATCH
═══════════════════════════════════════
--bg-dark #040208 · --purple-deep #030b1e · --purple-mid #051433 · --purple-bright #0055ff
--purple-glow rgba(0,85,255,.35) · --lavender #c6d7f0 · --white #fff
--text-secondary rgba(198,215,240,.72) · --border-light rgba(0,85,255,.15) · --border-active rgba(198,215,240,.4)
--max-width 1600px · --font-display 'EB Garamond' · --font-body 'Montserrat'
--rounded-button 0 · --ease-out cubic-bezier(0.16,1,0.3,1)
--transition-normal 0.35s that easing · --transition-slow 0.8s that easing
Absolutes: #000 (specs/footer/bands), #0b0813 (dropdown), #0c0916 (gallery item)

═══════════════════════════════════════
TYPE ROLE MAP (do not invent H3 / Bold XS / Regular L)
═══════════════════════════════════════
H1 .hero-title (+ .gradient-text) · H2 .parallax-title / .specs-title · H4 .footer-title
Bold L .scrolling-text__text.heading + .text-gradient · Bold M .spec-value · Bold S badges
Paragraph .hero-description / .parallax-description · Regular M .specs-value · Regular S footer links

═══════════════════════════════════════
SURFACES / BORDERS / GRADIENTS
═══════════════════════════════════════
ONLY glass: .site-header.scrolled → rgba(4,2,8,.65) + blur(15px) saturate(180%) after scrollY>20
Borders: --border-light | rgba(255,255,255,.08) | rgba(255,255,255,.05) in the documented places
Gradients required: hero .gradient-text 135deg; marquee .text-gradient 46deg silver; hero radial purple-deep→bg-dark; nav ::after; video overlay vignette; ring-core-glow

═══════════════════════════════════════
COMPONENTS / ICONS / MOTION
═══════════════════════════════════════
Buttons .btn-solid / .btn-outline with translateY(-2px) hovers; sharp corners
Nav underline + dropdowns + menu-toggle X morph + mobile-menu scale fade
Specs-row hover border rgba(0,85,255,.4)
Newsletter floating label with placeholder=" "
Gallery hover scale(1.05) over 0.8s var(--ease-out)
Icons: inline SVG currentColor only
Motion keep: marquee 30s; pulseGlow; rotateClockwise 60s / counter 45s; levitateWatch 5.5s; galaxy 4500; tilt lerp .08; parallax offsets [880,660,440,250,100,15]

═══════════════════════════════════════
FOLD-BY-FOLD CHECKLIST
═══════════════════════════════════════
[ ] Header glass/transparent/dropdowns/mobile
[ ] Intro video-only + decelerate freeze
[ ] Parallax sticky 6 layers + text blur-in
[ ] Hero galaxy + copy + rings + tilt
[ ] Marquee Renaissance ticker
[ ] Ambient 380px loop + vignette
[ ] Specs 10 rows centered
[ ] Gallery 4 squares
[ ] Footer 5-col + floating label + socials
[ ] Fonts EB Garamond + Montserrat
[ ] No pills / no purple SaaS / no .ds-* leakage
[ ] Unique IDs intact for JS

═══════════════════════════════════════
DELIVERABLES
═══════════════════════════════════════
1) Patch only non-compliant bits
2) Short changelog: fixed vs already correct
3) Keep copy unless a class/token swap requires markup tweak
4) Prefer surgical CSS/JS edits over full rewrite

NEGATIVE
- Do not treat docs scaffold as product
- Do not swap fonts to Cinzel/Inter
- Do not invent new tokens/type roles
- Do not remove galaxy/tilt/parallax/marquee/levitation
- Do not replace glass header with solid black
- Do not change brand assets unless paths are broken
```

Em Breve

# Conteúdo da Aula

O material desta aula estará disponível em breve. Utilize o menu do topo para navegar entre as aulas já publicadas.
