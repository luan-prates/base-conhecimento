# Materiais: Spotify 3D com astro e three.js (projeto)

Fonte: <https://spotify-3d.vercel.app/material>

Materiais · Aula 1

# Materiais do projeto

O material e os prompts foram organizados nas **Aulas 2 a 4** — utilize o menu no topo para navegar entre as aulas já publicadas.

[Baixar arquivos do projeto (.ZIP)](https://drive.google.com/file/d/1ug9UzYacTwvIqWN25ScIgt8bz-laz858/view?usp=sharing)

Inclui todas as 8 capas em alta resolução e faixas de áudio MP3

### Distribuição do Conteúdo no Curso

[

Aula 2

#### Fundação, Modelo 3D & Tela de Coleção

Contrato canônico, setup em Astro, modelagem da fita cassete em Three.js e pilha vertical 3D.](https://spotify-3d.vercel.app/material#aula-2)[

Aula 3

#### Modo Detalhe, Player iPod & Fio Verlet

Foco na fita com rotação livre, carcaça skeumórfica do iPod e cabo de física flexível no DOM.](https://spotify-3d.vercel.app/material#aula-3)[

Aula 4

#### Fundo Fluted Veil & Esfera Solaris

Shader GLSL de vidro canelado reativo à paleta da capa e visualizador esférico com Web Audio API.](https://spotify-3d.vercel.app/material#aula-4)

#### Atenção aos Assets e Cores

O projeto utiliza as imagens de capa em `public/covers/` para calcular dinamicamente a paleta cromática via Canvas (gerando o efeito de brilho e as 7 cores do shader de fundo). Certifique-se de extrair o pacote de arquivos para que a pasta `public/covers/` e os áudios em `public/audio/` estejam disponíveis.

Materiais · Aula 2

# Fundação, Modelo 3D & Tela de Coleção

Contrato canônico de arquitetura, scaffolding do projeto em Astro, modelagem física da fita cassete em Three.js e construção da tela inicial com a pilha vertical 3D.Arquitetura & Contrato

## Contrato Canônico e Estrutura dos Módulos

Regras de interface, dependências exatas, convenções estritas de nomenclatura e IDs de DOM que amarram todos os 9 prompts do Spotify 3D.

1. 

  Contrato Canônico

#### Contrato Canônico de Arquitetura

  Mapeamento de arquivos por prompt, assinaturas de métodos obrigatórias (createTapeShelf, TapeCable, FlutedBackground, SolarisPlayer) e convenções do ecossistema.

  

  

  Contrato de Arquitetura

  

`````
# Contrato Canônico

## Arquivos e o prompt que cria cada um
| Arquivo | Criado no |
|---|---|
| `package.json`, `astro.config.mjs`, `tsconfig.json` | 1 |
| `src/layouts/Layout.astro` | 1 |
| `src/data/albums.json` | 1 |
| `public/covers/*`, `public/audio/<artista>/*` | 1 (convenção) |
| `src/scripts/tape-shelf.js` | 2 (modelo) → 3 (câmera/scroll) → 4 (modo detalhe) |
| `src/pages/index.astro` | 3 (markup+coleção) → 4 (detalhe) → 5 (player) |
| `src/scripts/tape-cable.js` | 6 |
| `src/scripts/color-palette.js`, `src/scripts/fluted-background.js` | 7 |
| `src/scripts/solaris-player.js` | 8 |
| `src/pages/2.astro` | 9 |

## Dependências exatas
- `astro` ^7.2.6, `three` ^0.185.1. Nenhuma outra. Node >= 22.12.0.
- `RoundedBoxGeometry` vem de `three/examples/jsm/geometries/RoundedBoxGeometry.js`.

## Nomes que NÃO podem mudar (o prompt seguinte depende deles)

### Módulo da estante
```
export function createTapeShelf({ container, albums, onSelect, layout = 'stack' })
// retorna:
{ getFocusedCableAnchor(), setScroll(progress), setPlayback(index, playing),
  enter(index), exit(), destroy() }
```
`getFocusedCableAnchor()` devolve `{x, y}` em coordenadas de VIEWPORT (ou `null`
fora do modo detalhe), calculado com
`anchor.getWorldPosition(v).project(camera)` + `getBoundingClientRect()`.

### Demais módulos
```
export class TapeCable      { setActive(bool), destroy() }   // new TapeCable({ svg, getTapeAnchor, getPlayerAnchor })
export class FlutedBackground { setPalette(p), setActive(bool), destroy() }
export class SolarisPlayer  { attachAudio(a), prepareAudio(), setPlaying(bool),
                              setActive(bool), setPalette(p), destroy() }
export function extractCoverPalette(src, fallback) // Promise<{top,bottom,accent}>
```
Paleta é sempre `{ top, bottom, accent }` em hex string.

### Variáveis de estado em `index.astro` (declaradas no prompt 3, usadas em 4–8)
`root`, `catalog`, `albums`, `shelf`, `audio`, `albumIndex`, `trackIndex`,
`isPlaying`, `shuffleEnabled`, `repeatEnabled`, `collectionScrollY`,
`tapeCable`, `detailBackground`, `solarisPlayer`, `coverPaletteCache`,
e as funções `currentAlbum()`, `currentTrack()`, `openAlbum()`, `closeAlbum()`,
`updatePlayer()`, `loadTrack()`, `updateScroll()`, `syncCoverPalette()`.

### IDs de DOM
`#app` (com a classe `mode-detail`), `#cassette-rack`, `#rack-scroll`,
`#detail-background-canvas`, `#cassette-cable` (com `.cable-main` e
`.cable-shadow`), `#solaris-player-canvas`, `#player-jack`, `#play-button`,
`#previous-button`, `#next-button`, `#shuffle-button`, `#repeat-button`,
`#track-list`, `#progress-control`, `#back-button`, `#clock`,
`#player-cover`, `#player-state`, `#album-name`, `#album-year`,
`#track-name`, `#track-kicker`, `#track-number`, `#track-count`,
`#current-time`, `#total-time`.

## Camadas de empilhamento (risco apontado pelo agente C)
```
#detail-background   z-index: 0   (fundo WebGL, fixed)
#cassette-cable      z-index: 1   (SVG do fio, fixed)
#app.mode-detail::after z-index: 1 (vinheta)
.workspace, .topbar  z-index: 2   (fita 3D e iPod)
.side-rail           z-index: 6
```
O fio ficar em `z-index: 1` é o que faz ele ser OCLUÍDO pela fita e pelo iPod
em vez de pintado por cima — é o efeito, não um detalhe.

## Fontes (risco apontado pelo agente A)
`Fraunces` (400/500i/600/700) e `JetBrains Mono` (400/500/700) via Google Fonts,
e Font Awesome 6.7.2 via CDN — carregados no `Layout.astro` do PROMPT 1.
As texturas em canvas do PROMPT 2 desenham texto com `"JetBrains Mono"` e
`Georgia` pelo nome; se a fonte não estiver carregada no documento, a lombada
rasteriza com fallback genérico e o resultado muda. O código original não
espera `document.fonts.ready` — reproduza esse comportamento, mas garanta que
o `<link>` das fontes está no `<head>`.

## Idioma e conteúdo
Interface inteira em português do Brasil. Textos literais: "SPOTIFY 3D",
"arquivo de fitas · 001", "LOCAL MODE", "TOCANDO"/"PAUSADO", "FAIXAS DA FITA",
"TOCANDO AGORA", "FITA ORIGINAL · SIDE A", "ARRASTE PARA GIRAR", "coleção".
Relógio com `toLocaleTimeString('pt-BR', { hour12: false })`.
`````

Fundação & Setup

## Prompt 1 — Fundação, Dados e Identidade Visual

Scaffolding de um projeto Astro puro (sem Tailwind/frameworks), catálogo de álbuns em JSON, layout base e variáveis globais de cor e tipografia.

1. 

  Prompt de código

#### Fundação, Dados e Identidade Visual

  Configuração do package.json, astro.config.mjs, tsconfig.json, Layout.astro com fontes e variáveis de cor, e catálogo albums.json com os 8 álbuns do acervo.

  

  

  Prompt de Código

  

`````
# Prompt 1 — Fundação, dados e identidade visual do projeto "Spotify 3D"

Você vai criar do zero um projeto web chamado **Spotify 3D / arquivo de escuta**: uma estante 3D de fitas cassete, feita em Astro + Three.js, que roda 100% local (sem API do Spotify, sem backend). Este é o **primeiro** de uma sequência de 9 prompts. Neste momento **nada existe ainda**. Sua tarefa aqui é apenas a fundação: scaffolding, dependências, layout HTML base, catálogo de dados e tema global. Não implemente nenhuma cena 3D, nenhuma tela e nenhum player — os prompts seguintes farão isso.

Escreva todo o código e todos os textos de interface em **português do Brasil**.

---

#### 1. Scaffolding e dependências

Crie um projeto Astro mínimo (sem integrações, sem Tailwind, sem framework de UI). Os arquivos de configuração devem ficar exatamente assim:

`package.json`:

```json
{
  "name": "spotify-3d",
  "type": "module",
  "version": "0.0.1",
  "engines": {
    "node": ">=22.12.0"
  },
  "scripts": {
    "dev": "astro dev",
    "build": "astro build",
    "preview": "astro preview",
    "astro": "astro"
  },
  "dependencies": {
    "astro": "^7.2.6",
    "three": "^0.185.1"
  },
  "allowScripts": {
    "esbuild": true
  }
}
```

`astro.config.mjs`:

```js
// @ts-check
import { defineConfig } from 'astro/config';

// https://astro.build/config
export default defineConfig({});
```

`tsconfig.json`:

```json
{
  "extends": "astro/tsconfigs/strict",
  "include": [".astro/types.d.ts", "**/*"],
  "exclude": ["dist"]
}
```

Não há adaptador nem SSR: o site é estático. Todo o JavaScript de interação vive dentro de blocos `<script>` das páginas `.astro` (que o Astro empacota automaticamente como módulos ES) e em módulos ES puros dentro de `src/scripts/`.

Deixe um `.gitignore` padrão do Astro (ignorando `dist/`, `node_modules/`, `.astro/`).

---

#### 2. `src/layouts/Layout.astro`

Único layout do site. Recebe uma prop `title` com valor padrão. Conteúdo exato:

```astro
---
const { title = 'Spotify 3D / arquivo de escuta' } = Astro.props;
---
<!doctype html>
<html lang="pt-BR">
	<head>
		<meta charset="UTF-8" />
		<meta name="viewport" content="width=device-width" />
		<link rel="icon" type="image/svg+xml" href="/favicon.svg" />
		<meta name="generator" content={Astro.generator} />
		<link rel="preconnect" href="https://fonts.googleapis.com" />
		<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
		<link
			href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,600;0,9..144,700;1,9..144,500&family=JetBrains+Mono:wght@400;500;700&display=swap"
			rel="stylesheet"
		/>
		<link
			href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.7.2/css/all.min.css"
			rel="stylesheet"
		/>
		<title>{title}</title>
	</head>
	<body><slot /></body>
</html>

<style>
	:global(html), :global(body) { margin: 0; min-height: 100%; }
</style>
```

Pontos que **não podem** variar:

- `lang="pt-BR"` no `<html>`.
- Os dois `preconnect` para `fonts.googleapis.com` e `fonts.gstatic.com` (este último com `crossorigin`), **antes** do `<link>` da folha de estilo das fontes.
- A URL de fontes traz exatamente duas famílias: **Fraunces** com os eixos `ital,opsz,wght` nas combinações `0,9..144,400`, `0,9..144,600`, `0,9..144,700` e `1,9..144,500` (o último é o itálico peso 500, usado no nome da faixa em reprodução); e **JetBrains Mono** nos pesos `400;500;700`. `display=swap`.
- **Font Awesome 6.7.2 free** via CDN cdnjs (`.../font-awesome/6.7.2/css/all.min.css`). Os ícones usados adiante são `fa-solid fa-cassette-tape`, `fa-solid fa-shuffle`, `fa-solid fa-backward-step`, `fa-solid fa-play`, `fa-solid fa-pause`, `fa-solid fa-forward-step`, `fa-solid fa-repeat`, `fa-solid fa-arrow-right` e `fa-solid fa-hand-pointer`.
- Favicon SVG servido em `public/favicon.svg`. Crie um SVG quadrado simples (viewBox 0 0 128 128) com fundo transparente e um glifo de fita cassete em `#dca262` — ele só precisa existir e carregar sem erro.
- O `<body>` contém apenas `<slot />`. Nenhum wrapper extra.
- O `<style>` do layout é **scoped**, por isso usa `:global(html), :global(body)` para zerar a margem.

---

#### 3. Catálogo: `src/data/albums.json`

Este é o **único** banco de dados do projeto. É importado diretamente nas páginas `.astro` (`import library from '../data/albums.json';`) e serializado para o cliente via atributo `data-catalog`.

Schema do arquivo:

- Raiz: `{ "name": string, "version": number, "albums": Album[] }`
- `Album`: `{ id, title, shortTitle, artist, year, color, accent, ink, cover, tracks }`
  - `id` (string): slug único, usado na URL `?fita=<id>` e como nome do arquivo de capa.
  - `title` (string): título completo, exibido no player.
  - `shortTitle` (string): versão curta, usada na arte impressa da fita 3D quando o título completo não cabe.
  - `artist` (string).
  - `year` (number).
  - `color` (string hex): cor do **corpo/plástico** da fita e cor de fundo da etiqueta.
  - `accent` (string hex): cor de destaque — tarja da etiqueta, `--tint` da interface e semente da paleta.
  - `ink` (string hex): cor da **tipografia impressa** sobre a etiqueta; precisa contrastar com `color`.
  - `cover` (string): caminho absoluto de site para a capa, sempre `/covers/<id>.jpg`.
  - `tracks`: array de `{ title: string, src: string, duration: string }`, com `duration` no formato `M:SS` (texto, não número).

Convenção de assets (siga à risca):

- Capas: `public/covers/<id>.jpg`, imagem quadrada. Referenciadas como `/covers/<id>.jpg`.
- Áudio: `public/audio/<slug-do-artista>/NN-<slug-da-faixa>.mp3` — a pasta usa o **slug do artista** (não o id do álbum), `NN` é o número da faixa com dois dígitos, e o restante é o título da faixa em minúsculas, sem acentos, sem apóstrofos e com hifens no lugar de espaços (`Livin' on a Prayer` → `01-livin-on-a-prayer.mp3`; `Another Brick in the Wall, Pt. 1` → `01-another-brick-in-the-wall-pt-1.mp3`; `Don't` → `01-dont.mp3`).
- Mantenha um `public/audio/.gitkeep` para a pasta existir mesmo sem áudios versionados.
- Se um MP3 não existir, a interface continua funcionando (o `<audio>` simplesmente falha no `play()` e volta para o estado pausado); as capas, porém, devem existir.

Conteúdo **literal** do arquivo (oito álbuns, nesta ordem — a ordem define o empilhamento na estante):

```json
{
  "name": "Arquivo de escuta",
  "version": 2,
  "albums": [
    {
      "id": "guns-n-roses-appetite",
      "title": "Appetite for Destruction",
      "shortTitle": "Appetite",
      "artist": "Guns N' Roses",
      "year": 1987,
      "color": "#171419",
      "accent": "#ed2447",
      "ink": "#f7d879",
      "cover": "/covers/guns-n-roses-appetite.jpg",
      "tracks": [
        { "title": "Paradise City", "src": "/audio/guns-n-roses/01-paradise-city.mp3", "duration": "6:46" },
        { "title": "Welcome to the Jungle", "src": "/audio/guns-n-roses/02-welcome-to-the-jungle.mp3", "duration": "4:33" }
      ]
    },
    {
      "id": "acdc-back-in-black",
      "title": "Back in Black",
      "shortTitle": "Back in Black",
      "artist": "AC/DC",
      "year": 1980,
      "color": "#17181d",
      "accent": "#d8d9dc",
      "ink": "#f3f3ee",
      "cover": "/covers/acdc-back-in-black.jpg",
      "tracks": [
        { "title": "Back in Black", "src": "/audio/acdc/01-back-in-black.mp3", "duration": "4:15" },
        { "title": "Shoot to Thrill", "src": "/audio/acdc/02-shoot-to-thrill.mp3", "duration": "5:17" },
        { "title": "Hells Bells", "src": "/audio/acdc/03-hells-bells.mp3", "duration": "5:12" }
      ]
    },
    {
      "id": "taylor-swift-reputation",
      "title": "reputation",
      "shortTitle": "reputation",
      "artist": "Taylor Swift",
      "year": 2017,
      "color": "#d5d1ca",
      "accent": "#26262b",
      "ink": "#18181c",
      "cover": "/covers/taylor-reputation.jpg",
      "tracks": [
        { "title": "Look What You Made Me Do", "src": "/audio/taylor-swift/01-look-what-you-made-me-do.mp3", "duration": "3:31" }
      ]
    },
    {
      "id": "ed-sheeran-x",
      "title": "x / Multiply",
      "shortTitle": "x / Multiply",
      "artist": "Ed Sheeran",
      "year": 2014,
      "color": "#24d765",
      "accent": "#07130c",
      "ink": "#07130c",
      "cover": "/covers/ed-sheeran-x.jpg",
      "tracks": [
        { "title": "Don't", "src": "/audio/ed-sheeran/01-dont.mp3", "duration": "3:39" }
      ]
    },
    {
      "id": "queen-greatest-hits-ii",
      "title": "Greatest Hits II",
      "shortTitle": "Greatest Hits II",
      "artist": "Queen",
      "year": 1991,
      "color": "#073d4d",
      "accent": "#e9ad36",
      "ink": "#17242a",
      "cover": "/covers/queen-greatest-hits-ii.jpg",
      "tracks": [
        { "title": "Bohemian Rhapsody", "src": "/audio/queen/01-bohemian-rhapsody.mp3", "duration": "5:58" }
      ]
    },
    {
      "id": "pink-floyd-the-wall",
      "title": "The Wall",
      "shortTitle": "The Wall",
      "artist": "Pink Floyd",
      "year": 1979,
      "color": "#e5edf2",
      "accent": "#ef2939",
      "ink": "#213d56",
      "cover": "/covers/pink-floyd-the-wall.jpg",
      "tracks": [
        { "title": "Another Brick in the Wall, Pt. 1", "src": "/audio/pink-floyd/01-another-brick-in-the-wall-pt-1.mp3", "duration": "3:12" }
      ]
    },
    {
      "id": "bon-jovi-greatest-hits",
      "title": "Greatest Hits",
      "shortTitle": "Greatest Hits",
      "artist": "Bon Jovi",
      "year": 2010,
      "color": "#121111",
      "accent": "#e3a631",
      "ink": "#211813",
      "cover": "/covers/bon-jovi-greatest-hits.jpg",
      "tracks": [
        { "title": "Livin' on a Prayer", "src": "/audio/bon-jovi/01-livin-on-a-prayer.mp3", "duration": "4:11" }
      ]
    },
    {
      "id": "blue-swede-hooked-on-a-feeling",
      "title": "Hooked on a Feeling",
      "shortTitle": "Hooked on a Feeling",
      "artist": "Blue Swede",
      "year": 1974,
      "color": "#f2c928",
      "accent": "#4f9ed1",
      "ink": "#17232b",
      "cover": "/covers/blue-swede-hooked-on-a-feeling.jpg",
      "tracks": [
        { "title": "Hooked on a Feeling", "src": "/audio/blue-swede/01-hooked-on-a-feeling.mp3", "duration": "2:48" }
      ]
    }
  ]
}
```

Crie as oito capas em `public/covers/` com exatamente esses nomes de arquivo `.jpg`, quadradas (recomendado 800×800), usando arte própria ou placeholder gerado a partir de `color` + `accent` + `ink` do álbum. Elas **precisam existir** porque a paleta da interface é extraída da imagem em tempo de execução (prompt 7/8) e porque a capa aparece no player.

---

#### 4. `README.md`

Conteúdo exato:

```md
# Spotify 3D / arquivo de escuta

Uma estante 3D para organizar e ouvir uma coleção musical local. A interface usa Astro e CSS 3D; não há integração com a API do Spotify.

## Como adicionar um álbum

1. Coloque a capa quadrada em `public/covers/`.
2. Coloque os arquivos de áudio em `public/audio/<id-do-album>/`.
3. Adicione o álbum em `src/data/albums.json`.

Exemplo:

```json
{
  "id": "meu-album",
  "title": "Meu Álbum",
  "shortTitle": "Meu Álbum",
  "artist": "Minha Banda",
  "year": 2026,
  "color": "#b46e49",
  "cover": "/covers/meu-album.jpg",
  "tracks": [
    {
      "title": "Minha Música",
      "src": "/audio/meu-album/01-minha-musica.mp3",
      "duration": "3:42"
    }
  ]
}
```

## Desenvolvimento

```sh
npm install
npm run dev
```

O player usa o elemento de áudio nativo do navegador. Os caminhos cadastrados podem apontar para MP3, WAV ou OGG.

## Validação

```sh
npm run build
```
```

---

#### 5. Tema global

O tema base vive num bloco `<style is:global>` dentro de `src/pages/index.astro` (a página será criada no prompt 3; se ela ainda não existir, crie-a agora contendo apenas `<Layout title="Spotify 3D / arquivo de escuta"><div id="app"></div></Layout>` e este bloco de estilo, que os prompts seguintes vão preencher). As regras base, literais:

```css
html { background: #201819; }
body { min-width: 0; margin: 0; background: #201819; color: #f1eadf; font-family: "JetBrains Mono", "SFMono-Regular", Consolas, monospace; }
* { box-sizing: border-box; }
button { font: inherit; }

#app { --tint: #886644; position: relative; min-height: 100svh; overflow-x: clip; background: #201819; transition: background 1.1s ease; }
```

Decisões que precisam ser respeitadas em todo o projeto:

- **Fundo institucional `#201819`** (marrom-esverdeado quase preto) e **texto `#f1eadf`** (branco-osso). O mesmo `#201819` aparece em `html` e em `body` para que o "overscroll" do navegador não mostre branco.
- **A fonte padrão do documento é monoespaçada** (`"JetBrains Mono", "SFMono-Regular", Consolas, monospace`). A serifada **Fraunces** é aplicada pontualmente, sempre com o fallback `Georgia, serif`, em títulos, nome do álbum, nome da faixa e nomes de faixas da lista. Nunca troque a fonte padrão do `body` para serifada.
- **`--tint`** é a variável central de cor dinâmica, declarada em `#app` com o valor de partida `#886644`. Ela é reescrita em tempo de execução via `root.style.setProperty('--tint', ...)` quando uma fita é aberta: primeiro imediatamente com o `color` do álbum, depois com o `accent` extraído da capa. Todo efeito de cor variável da interface (o brilho atrás da fita, por exemplo) deve ler `var(--tint)`.
- `overflow-x: clip` em `#app` evita barra horizontal causada por elementos posicionados fora da viewport.
- `transition: background 1.1s ease` em `#app` faz a transição suave entre o fundo sólido da coleção e o fundo transparente (revelando o canvas de fundo) no modo detalhe.
- `* { box-sizing: border-box; }` e `button { font: inherit; }` são globais e não devem ser esquecidos — vários controles dependem disso para não herdar a fonte do sistema.
- `#app.mode-detail` será a classe-chave que alterna a interface inteira entre as duas telas. Não a implemente agora; apenas saiba que ela existe e que praticamente todo seletor do projeto será prefixado por `#app:not(.mode-detail)` (coleção) ou `#app.mode-detail` (detalhe).

---

#### 6. Estrutura final de arquivos do projeto

Ao fim dos 9 prompts o projeto terá exatamente esta estrutura. Crie agora só o que este prompt pede, mas já monte as pastas vazias:

```
astro.config.mjs
package.json
tsconfig.json
README.md
.gitignore
public/
  favicon.svg
  covers/
    guns-n-roses-appetite.jpg
    acdc-back-in-black.jpg
    taylor-reputation.jpg
    ed-sheeran-x.jpg
    queen-greatest-hits-ii.jpg
    pink-floyd-the-wall.jpg
    bon-jovi-greatest-hits.jpg
    blue-swede-hooked-on-a-feeling.jpg
  audio/
    .gitkeep
    guns-n-roses/01-paradise-city.mp3
    guns-n-roses/02-welcome-to-the-jungle.mp3
    acdc/01-back-in-black.mp3
    acdc/02-shoot-to-thrill.mp3
    acdc/03-hells-bells.mp3
    taylor-swift/01-look-what-you-made-me-do.mp3
    ed-sheeran/01-dont.mp3
    queen/01-bohemian-rhapsody.mp3
    pink-floyd/01-another-brick-in-the-wall-pt-1.mp3
    bon-jovi/01-livin-on-a-prayer.mp3
    blue-swede/01-hooked-on-a-feeling.mp3
src/
  data/albums.json
  layouts/Layout.astro
  pages/index.astro
  pages/2.astro
  scripts/tape-shelf.js
  scripts/fluted-background.js
  scripts/solaris-player.js
  scripts/color-palette.js
  scripts/tape-cable.js
```

Repare que a capa do reputation é `taylor-reputation.jpg`, embora o id seja `taylor-swift-reputation` — respeite o campo `cover` do JSON, ele é a fonte da verdade.

---

#### 7. Mapa da sequência (para você saber onde tudo encaixa)

Os prompts seguintes criarão, nesta ordem:

2. `src/scripts/tape-shelf.js` — a fita cassete 3D em Three.js: geometria do casco moldado (`RoundedBoxGeometry`), etiqueta e face impressa desenhadas em `<canvas>` e aplicadas como `CanvasTexture`, carretéis dentados que giram, janela e fita magnética, soquete e plugue do fone. Exporta `createTapeShelf({ container, albums, onSelect, layout })`.
3. `src/pages/index.astro` — **tela de coleção**: pilha vertical de fitas, câmera inclinada, scroll da página traduzido em progresso 3D, hover, topbar e trilho lateral.
4. Ainda em `src/pages/index.astro` — **tela de detalhe**: a fita focada deitando para a câmera, arrastar para girar, grid do workspace, roteamento por `?fita=<id>`.
5. `src/pages/index.astro` + CSS — o **iPod** de vidro e alumínio no lado direito do modo detalhe (`.now-playing`, `.player-shell`, `.ipod-screen`, lista de faixas, click-wheel).
6. `src/scripts/tape-cable.js` — o **fio** SVG que liga o plugue da fita ao jack do iPod.
7. `src/scripts/fluted-background.js` + `src/scripts/color-palette.js` — o **fundo canelado** WebGL do modo detalhe e a extração de paleta da capa.
8. `src/scripts/solaris-player.js` — a **esfera Solaris** reativa ao áudio dentro da tela do iPod.
9. `src/pages/2.astro` — a **estante de lombadas**, rota alternativa `/2`.

Encerre este prompt com `npm install` e `npm run build` passando sem erro.

---
`````

Three.js & 3D

## Prompt 2 — Modelo 3D da Fita Cassete

Implementação procedimental em Three.js em tape-shelf.js: carcaça com cantos arredondados, carretéis giratórios, rótulo impresso no Canvas 2D e materiais físicos.

1. 

  Prompt Three.js

#### Modelo 3D da Fita Cassete (tape-shelf.js)

  Constantes de dimensão, texturas procedurais via Canvas 2D (lombada e face da fita), MeshPhysicalMaterial com iluminação cinematográfica e carregamento assíncrono de capas.

  

  

  Prompt de Código

  

`````
# Prompt 2 — Modelo 3D da fita cassete

Você vai criar o arquivo `src/scripts/tape-shelf.js` de um projeto Astro chamado "Spotify 3D", que renderiza uma estante 3D de fitas cassete com Three.js. Neste prompt você implementa **apenas o modelo 3D da fita cassete**: constantes de dimensão, texturas procedurais, texturas de canvas 2D (rótulo de lombada e face impressa), materiais, peças internas do modo detalhe, iluminação, setup do renderer, giro dos carretéis, carregamento assíncrono da capa e `destroy()`. A lógica de câmera, scroll, hover, transição entre telas, player de áudio, fio/cabo flexível e shaders de fundo virão em prompts seguintes — não invente essas partes além do mínimo indicado aqui.

**Dependências e ambiente.** O projeto usa `astro` ^7.2.6 e `three` ^0.185.1 (Node >= 22.12.0), com `"type": "module"`. Escreva ES modules puros, com tabulação como indentação e aspas simples em strings JavaScript. Importe de `'three'` exatamente: `Scene, PerspectiveCamera, WebGLRenderer, AmbientLight, DirectionalLight, HemisphereLight, MeshPhysicalMaterial, CylinderGeometry, ExtrudeGeometry, Shape, Path, Mesh, Group, CanvasTexture, Raycaster, Vector2, Vector3, Color, Clock, NoColorSpace, SRGBColorSpace, RepeatWrapping`; e importe `RoundedBoxGeometry` de `'three/examples/jsm/geometries/RoundedBoxGeometry.js'`.

**Contrato de interface (obrigatório, exatamente assim).** O arquivo exporta uma única função nomeada:

```js
export function createTapeShelf({ container, albums, onSelect, layout = 'stack' }) { ... }
```

e essa função retorna um objeto com exatamente estes métodos: `getFocusedCableAnchor()`, `setScroll(progress)`, `setPlayback(index, playing)`, `enter(index)`, `exit()`, `destroy()`. Cada item de `albums` tem o formato `{ id, title, shortTitle, artist, year, color, accent, ink, cover, tracks: [{ title, src, duration }] }`, onde `color` é a cor da carcaça em hexadecimal (ex.: `"#171419"`), `accent` é a cor de destaque (ex.: `"#ed2447"`), `ink` a cor de tinta, `cover` um caminho público de imagem (ex.: `"/covers/acdc-back-in-black.jpg"`) e `year` um número. Os dados vêm de `src/data/albums.json`. Mesmo que a lógica de modo/câmera venha depois, a assinatura e o formato de dados precisam ser exatamente estes desde já.

---

#### 1. Constantes de dimensão (no topo do módulo, fora da função)

```js
const SPINE_WIDTH = 4.25;
const SPINE_HEIGHT = 0.52;
const SPINE_DEPTH = SPINE_WIDTH / 1.56;
const SHELL_RADIUS = 0.15;
const SHELL_SEGMENTS = 8;
const GAP = 0.4;
const LIST_PITCH = -0.26;
const LIST_CAMERA_OFFSET = 2.1;
const LABEL_W = 2048;
const LABEL_H = Math.round(LABEL_W * SPINE_HEIGHT / SPINE_WIDTH);
const FACE_W = 1800;
const FACE_H = Math.round(FACE_W / 1.56);
const REEL_RADIUS = SPINE_DEPTH * 0.08;
const REEL_OFFSET_X = SPINE_WIDTH * 0.182;
const REEL_OFFSET_Z = SPINE_DEPTH * 0.16;
const CABLE_OUTLET_X = SPINE_WIDTH / 2;
const CABLE_OUTLET_Y = -SPINE_HEIGHT * 0.12;
const CABLE_OUTLET_Z = SPINE_DEPTH * 0.4;
const REEL_Y = SPINE_HEIGHT / 2 + 0.002;
const REEL_SPIN_SPEED = 0.045;
const REEL_DEPTH = 0.008;
const REEL_CAVITY_DEPTH = 0.014;
const WINDOW_WIDTH = SPINE_WIDTH * 0.7;
const WINDOW_DEPTH = SPINE_DEPTH * 0.22;
```

Mantenha as fórmulas literais (`SPINE_WIDTH / 1.56`, `SPINE_DEPTH * 0.08` etc.), não substitua por números já calculados. Justificativa física de cada uma, que você deve preservar como comentários no código:

- `SPINE_WIDTH = 4.25` e `SPINE_HEIGHT = 0.52`: na vista de coleção a fita aparece deitada, mostrando a lombada longa; 0.52 de altura é grosso o bastante para não parecer uma tira esticada.
- `SPINE_DEPTH = SPINE_WIDTH / 1.56`: uma carcaça real de cassete mede ~100 mm × 64 mm, ou seja ~1.56:1. Essa é a proporção da face `+y` ("topo") quando ela é inclinada em direção à câmera. Se a profundidade fosse a fatia fina que a metáfora de "lombada de livro" sugere, a face impressa sairia esticada e cortada nas bordas quando focada. Resultado ≈ 2.7244.
- `SHELL_RADIUS = 0.15` e `SHELL_SEGMENTS = 8`: carcaças de cassete são plástico injetado — toda aresta e canto é suavemente arredondado, não 90° duro. Use um único raio compartilhado, ligeiramente cheio, para todas as arestas, para que frente, topo e laterais leiam como um corpo injetado contínuo. Os segmentos extras deixam a silhueta lisa sem alterar as dimensões externas.
- `GAP = 0.4`: espaço vertical entre fitas empilhadas.
- `LIST_PITCH = -0.26` e `LIST_CAMERA_OFFSET = 2.1`: apenas declare-os (serão consumidos pelo prompt de câmera). Não os use no modelo.
- `LABEL_H = Math.round(LABEL_W * SPINE_HEIGHT / SPINE_WIDTH)` = 251 px: casa a textura do rótulo com a proporção real da face `+z` para que a tipografia não fique horizontalmente distorcida quando o Three.js a mapeia na caixa arredondada.
- `FACE_H = Math.round(FACE_W / 1.56)` = 1154 px: mesma proporção 1.56:1 da face superior.
- `REEL_RADIUS`, `REEL_OFFSET_X`, `REEL_OFFSET_Z`: posição/tamanho reais dos dois cubos de carretel na face `+y`, casando com a janela desenhada em `drawCassetteFace` (as frações `winX/winW/winY/winH` descritas adiante). Eles alimentam discos 3D girantes de verdade em vez de um desenho estático, para que os carretéis possam rodar durante a reprodução.
- `CABLE_OUTLET_X/Y/Z`: a saída de fone fica na aresta direita da carcaça, não na face impressa; o plugue portanto acompanha esse lado físico quando a fita gira.
- `REEL_Y = SPINE_HEIGHT / 2 + 0.002`: mantém as peças móveis parcialmente afundadas na carcaça — as bordas superiores ainda pegam luz, mas os dentes leem como estando dentro da janela do cassete.
- `REEL_SPIN_SPEED = 0.045`, `REEL_DEPTH = 0.008`, `REEL_CAVITY_DEPTH = 0.014`, `WINDOW_WIDTH = SPINE_WIDTH * 0.7`, `WINDOW_DEPTH = SPINE_DEPTH * 0.22`.

---

#### 2. Funções utilitárias de cor

```js
function mix(hex, target, amount) {
	const c = new Color(hex || '#888888');
	c.lerp(new Color(target), amount);
	return `#${c.getHexString()}`;
}

function luminance(hex) {
	const c = new Color(hex || '#888888');
	return 0.299 * c.r + 0.587 * c.g + 0.114 * c.b;
}

function reelTint(hex) {
	const color = new Color(hex || '#888888');
	const hsl = {};
	color.getHSL(hsl);
	const shellIsDark = luminance(hex) < 0.42;
	const saturation = Math.min(0.78, Math.max(hsl.s, 0.18));
	const lightness = shellIsDark
		? Math.min(0.68, Math.max(0.5, hsl.l + 0.28))
		: Math.max(0.18, hsl.l - 0.25);
	color.setHSL(hsl.h, saturation, lightness);
	return `#${color.getHexString()}`;
}

function labelBackground(album) {
	const shell = album.color || '#888888';
	const shellIsDark = luminance(shell) < 0.3;
	return mix(shell, '#ffffff', shellIsDark ? 0.62 : 0.34);
}

function labelAccent(album) {
	const color = new Color(album.accent || album.color || '#d1a95a');
	const hsl = {};
	color.getHSL(hsl);
	color.setHSL(hsl.h, Math.max(0.34, hsl.s), Math.max(0.58, Math.min(0.74, hsl.l + 0.16)));
	return `#${color.getHexString()}`;
}
```

`reelTint` preserva o matiz do álbum e desloca só o valor o suficiente para longe da carcaça, revelando os dentes moldados; o piso de saturação em 0.18 impede que capas pálidas ou quase pretas colapsem num carretel bege/cinza genérico. `labelBackground` é declarada e mantida no módulo mesmo não sendo consumida no desenho final do rótulo — mantenha-a. Observe que `luminance` usa limiar 0.42 em `reelTint` e 0.3 em `labelBackground`; não unifique.

---

#### 3. Ruído semeado e mapas procedurais de superfície

Implemente exatamente (o hash é FNV-1a seguido de um xorshift de 32 bits; qualquer outro gerador muda visualmente o grão):

```js
function seededRandom(seed) {
	let state = 2166136261;
	for (const char of String(seed)) state = Math.imul(state ^ char.charCodeAt(0), 16777619);
	return () => {
		state += state << 13;
		state ^= state >>> 7;
		state += state << 3;
		state ^= state >>> 17;
		state += state << 5;
		return (state >>> 0) / 4294967296;
	};
}

function fract(value) {
	return value - Math.floor(value);
}

function createValueNoise(seed, cells = 24) {
	const random = seededRandom(seed);
	const grid = Array.from({ length: cells }, () =>
		Array.from({ length: cells }, () => random()),
	);

	return (u, v, frequency = 1) => {
		const x = fract(u * frequency) * cells;
		const y = fract(v * frequency) * cells;
		const x0 = Math.floor(x);
		const y0 = Math.floor(y);
		const x1 = (x0 + 1) % cells;
		const y1 = (y0 + 1) % cells;
		const tx = x - x0;
		const ty = y - y0;
		const sx = tx * tx * (3 - 2 * tx);
		const sy = ty * ty * (3 - 2 * ty);
		const top = grid[y0][x0] * (1 - sx) + grid[y0][x1] * sx;
		const bottom = grid[y1][x0] * (1 - sx) + grid[y1][x1] * sx;
		return top * (1 - sy) + bottom * sy;
	};
}

function fbm(noise, u, v, frequency, octaves = 3) {
	let total = 0;
	let amplitude = 0.5;
	let normalization = 0;
	for (let i = 0; i < octaves; i += 1) {
		total += noise(u, v, frequency) * amplitude;
		normalization += amplitude;
		frequency *= 2;
		amplitude *= 0.5;
	}
	return total / normalization;
}
```

E a fábrica de mapas, também literal:

```js
function createSurfaceMaps(seed, { paper = false } = {}) {
	const size = 128;
	const noise = createValueNoise(seed, 24);
	const heightAt = (u, v) => {
		const macro = fbm(noise, u, v, 2, 3);
		const micro = fbm(noise, u, v, paper ? 18 : 28, 2);
		if (!paper) return macro * 0.42 + micro * 0.58;
		const fibers = Math.sin((u * 64 + v * 5) * Math.PI * 2) * 0.5 + 0.5;
		return macro * 0.34 + micro * 0.46 + fibers * 0.2;
	};

	const roughCanvas = document.createElement('canvas');
	roughCanvas.width = size;
	roughCanvas.height = size;
	const normalCanvas = document.createElement('canvas');
	normalCanvas.width = size;
	normalCanvas.height = size;
	const roughContext = roughCanvas.getContext('2d');
	const normalContext = normalCanvas.getContext('2d');
	const roughData = roughContext.createImageData(size, size);
	const normalData = normalContext.createImageData(size, size);
	const encode = (value) => Math.max(0, Math.min(255, Math.round(value)));

	for (let y = 0; y < size; y += 1) {
		for (let x = 0; x < size; x += 1) {
			const u = x / size;
			const v = y / size;
			const height = heightAt(u, v);
			const offset = (y * size + x) * 4;
			const roughness = paper
				? 0.82 + (height - 0.5) * 0.16
				: 0.65 + (height - 0.5) * 0.23;
			const dx = heightAt(u + 1 / size, v) - heightAt(u - 1 / size, v);
			const dy = heightAt(u, v + 1 / size) - heightAt(u, v - 1 / size);
			roughData.data[offset] = encode(roughness * 255);
			roughData.data[offset + 1] = encode(roughness * 255);
			roughData.data[offset + 2] = encode(roughness * 255);
			roughData.data[offset + 3] = 255;
			const normalStrength = paper ? 300 : 240;
			normalData.data[offset] = encode(128 - dx * normalStrength);
			normalData.data[offset + 1] = encode(128 - dy * normalStrength);
			normalData.data[offset + 2] = 255;
			normalData.data[offset + 3] = 255;
		}
	}

	roughContext.putImageData(roughData, 0, 0);
	normalContext.putImageData(normalData, 0, 0);
	const configureMap = (canvas, repeat) => {
		const texture = new CanvasTexture(canvas);
		texture.colorSpace = NoColorSpace;
		texture.wrapS = RepeatWrapping;
		texture.wrapT = RepeatWrapping;
		texture.repeat.set(repeat, repeat);
		texture.anisotropy = 8;
		texture.needsUpdate = true;
		return texture;
	};
	return {
		roughnessMap: configureMap(roughCanvas, paper ? 2 : 3),
		normalMap: configureMap(normalCanvas, paper ? 2 : 3),
	};
}
```

Pontos que não podem mudar: tamanho 128×128; grid de ruído 24×24; `NoColorSpace` (mapas de dados, não de cor); `RepeatWrapping` nos dois eixos; `repeat` 2 para papel e 3 para plástico; `anisotropy = 8`; derivadas centrais com passo `1 / size`; sinal negativo em `128 - d * normalStrength`; canal azul fixo em 255. A variante `paper` adiciona fibras senoidais de alta frequência em U (`u * 64 + v * 5`), reduz o peso do macro/micro e usa `normalStrength` 300 em vez de 240.

---

#### 4. Helpers de canvas

```js
function roundRect(ctx, x, y, w, h, r) {
	ctx.beginPath();
	ctx.moveTo(x + r, y);
	ctx.arcTo(x + w, y, x + w, y + h, r);
	ctx.arcTo(x + w, y + h, x, y + h, r);
	ctx.arcTo(x, y + h, x, y, r);
	ctx.arcTo(x, y, x + w, y, r);
	ctx.closePath();
}

function drawImageCover(ctx, img, x, y, w, h) {
	const scale = Math.max(w / img.width, h / img.height);
	const sw = w / scale;
	const sh = h / scale;
	const sx = (img.width - sw) / 2;
	const sy = (img.height - sh) / 2;
	ctx.drawImage(img, sx, sy, sw, sh, x, y, w, h);
}
```

`roundRect` apenas monta o caminho — ela **não** preenche nem traça. Vários trechos abaixo dependem de chamar `ctx.fill()` logo depois com um estilo diferente, reaproveitando o mesmo caminho ainda aberto no contexto. Preserve essa mecânica.

---

#### 5. `drawLabel(album, coverImage)` — textura da lombada (`+z`), 2048 × 251

Crie um `<canvas>` de `LABEL_W` × `LABEL_H`, contexto 2D, e desenhe **nesta ordem exata**:

1. `const shell = album.color || '#888888'; const accent = labelAccent(album); const darkLabel = mix(shell, '#07080a', 0.82);`
2. Fundo total: `ctx.fillStyle = '#08090a'; ctx.fillRect(0, 0, width, height);`
3. `const inset = 16;` monte `roundRect(ctx, inset, inset, width - inset * 2, height - inset * 2, 26)`, `ctx.fillStyle = darkLabel; ctx.fill();`
4. Brilho (sheen): `ctx.createLinearGradient(0, 0, width, height)` com paradas `0 → 'rgba(255,255,255,.13)'`, `0.28 → 'rgba(255,255,255,0)'`, `1 → 'rgba(0,0,0,.2)'`; `ctx.fillStyle = sheen; ctx.fill();` — sem recriar o caminho, ou seja, o degradê preenche o **mesmo** retângulo arredondado do passo 3.
5. Barra de accent na borda esquerda: `ctx.fillStyle = accent; ctx.fillRect(inset, inset, 9, height - inset * 2);`
6. Grão semeado: `const grain = seededRandom(`${album.id || album.title}-spine`);` depois `ctx.save()`, remonte o mesmo `roundRect(inset, inset, width - 32, height - 32, 26)`, `ctx.clip()`, e faça 900 iterações:
   ```js
   for (let i = 0; i < 900; i += 1) {
   	const alpha = 0.012 + grain() * 0.022;
   	ctx.fillStyle = grain() > 0.52 ? `rgba(255,255,255,${alpha})` : `rgba(0,0,0,${alpha})`;
   	ctx.fillRect(grain() * width, grain() * height, 1 + grain() * 2, 1 + grain());
   }
   ```
   A ordem das chamadas a `grain()` importa (são 6 por partícula, nesta sequência); qualquer reordenação muda o padrão. Depois `ctx.restore()`.
7. Miniatura da capa: `const coverSize = height - 54; const coverX = 46; const coverY = (height - coverSize) / 2;` → `ctx.save()`, `roundRect(ctx, coverX, coverY, coverSize, coverSize, 12)`, `ctx.clip()`. Se `coverImage` existir, `drawImageCover(ctx, coverImage, coverX, coverY, coverSize, coverSize)`. Senão, degradê linear de `(coverX, coverY)` a `(coverX + coverSize, coverY + coverSize)` com `0 → accent` e `1 → shell`, preenchendo o quadrado, e por cima a inicial do título: `ctx.fillStyle = 'rgba(0,0,0,.38)'`, `ctx.font = `700 ${Math.round(coverSize * 0.39)}px Georgia, serif``, `textAlign = 'center'`, `textBaseline = 'middle'`, texto `(album.title || '?').slice(0, 1).toUpperCase()` no centro do quadrado. `ctx.restore()`. Depois, fora do clip, contorne: `ctx.strokeStyle = 'rgba(255,255,255,.5)'; ctx.lineWidth = 3;` mesmo `roundRect(..., 12)` e `ctx.stroke()`.
8. Tipografia (todas as coordenadas em pixels do canvas de 2048 × 251):
   - `const textX = coverX + coverSize + 38; const yearX = width - 54;`
   - Artista: `ctx.fillStyle = accent; ctx.font = '700 23px "JetBrains Mono", monospace'; ctx.letterSpacing = '3px'; ctx.textBaseline = 'middle'; ctx.fillText((album.artist || 'ARTISTA').toUpperCase(), textX, 68);`
   - `ctx.letterSpacing = '0px';`
   - Título: `ctx.fillStyle = '#fffdf7'; ctx.font = '700 62px Georgia, "Times New Roman", serif'; ctx.fillText(album.title || '', textX, 136, yearX - textX - 32);` (o terceiro argumento é `maxWidth`, comprimindo títulos longos).
   - Legenda: `ctx.fillStyle = 'rgba(255,255,255,.6)'; ctx.font = '400 21px "JetBrains Mono", monospace'; ctx.fillText('ARQUIVO DE FITAS · SIDE A', textX, 184);`
   - Ano alinhado à direita: `ctx.textAlign = 'right'; ctx.fillStyle = accent; ctx.font = '700 26px "JetBrains Mono", monospace'; ctx.fillText(String(album.year || ''), yearX, height / 2); ctx.textAlign = 'left';`
9. Retorne `new CanvasTexture(canvas)` com `colorSpace = SRGBColorSpace` e `anisotropy = 8`.

---

#### 6. `drawIntegratedReel(ctx, x, y, radius, color)` — carretel "assado" na textura

```js
function drawIntegratedReel(ctx, x, y, radius, color) {
	ctx.save();
	ctx.beginPath();
	ctx.arc(x, y, radius * 1.12, 0, Math.PI * 2);
	ctx.fillStyle = 'rgba(0,0,0,.76)';
	ctx.fill();

	ctx.beginPath();
	const points = 24;
	for (let index = 0; index <= points; index += 1) {
		const angle = index / points * Math.PI * 2;
		const outer = index % 2 === 0 ? radius : radius * 0.82;
		const px = x + Math.cos(angle) * outer;
		const py = y + Math.sin(angle) * outer;
		if (index === 0) ctx.moveTo(px, py);
		else ctx.lineTo(px, py);
	}
	ctx.closePath();
	ctx.fillStyle = color;
	ctx.fill();
	ctx.strokeStyle = 'rgba(255,255,255,.24)';
	ctx.lineWidth = Math.max(1, radius * 0.07);
	ctx.stroke();

	ctx.beginPath();
	ctx.arc(x, y, radius * 0.31, 0, Math.PI * 2);
	ctx.fillStyle = '#0b0a09';
	ctx.fill();
	ctx.strokeStyle = 'rgba(255,255,255,.2)';
	ctx.stroke();
	ctx.restore();
}
```

Isto é o **LOD da coleção**: na vista de estante, onde todas as fitas aparecem pequenas e vistas de lado, os cubos dos carretéis são pintados dentro da própria textura da carcaça, de modo que o cassete é uma superfície única e ininterrupta em ângulos rasantes — sem geometria extra, sem custo de draw call, sem z-fighting de peças coplanares. Só a fita selecionada troca essa sugestão plana pelo mecanismo 3D embutido e giratório descrito na seção 8. Os dois níveis coexistem: o desenho continua na textura mesmo no modo detalhe, ficando escondido atrás das peças 3D que se sobrepõem exatamente nas mesmas posições.

---

#### 7. `drawCassetteFace(album, coverImage)` — textura da face superior (`+y`), 1800 × 1154

Canvas de `FACE_W` × `FACE_H`. Variáveis iniciais: `const shell = album.color || '#c23b3b'; const accent = album.accent || '#f2c14e'; const ink = album.ink || '#f4ede0';` (declare `ink` mesmo sem consumi-lo), `const w = canvas.width; const h = canvas.height; const r = w * 0.03;`. Ordem exata:

1. **Carcaça**: `roundRect(ctx, 0, 0, w, h, r)`, `ctx.fillStyle = shell; ctx.fill();`
2. **Sombreamento**: `ctx.createLinearGradient(0, 0, w, h)` com `0 → 'rgba(255,255,255,.10)'`, `0.4 → 'rgba(255,255,255,0)'`, `1 → 'rgba(0,0,0,.16)'`; `ctx.fillStyle = shading; ctx.fill();` (de novo reaproveitando o caminho arredondado ainda ativo).
3. `ctx.save()`, `roundRect(ctx, 0, 0, w, h, r)`, `ctx.clip()` — tudo dos passos 4 a 13 fica recortado dentro da carcaça.
4. **Grão plástico semeado**: `const plasticGrain = seededRandom(`${album.id || album.title}-${shell}-plastic`);` e 850 partículas:
   ```js
   for (let i = 0; i < 850; i += 1) {
   	const alpha = 0.012 + plasticGrain() * 0.025;
   	ctx.fillStyle = plasticGrain() > 0.5
   		? `rgba(255,255,255,${alpha})`
   		: `rgba(0,0,0,${alpha})`;
   	ctx.fillRect(plasticGrain() * w, plasticGrain() * h, 1 + plasticGrain() * 3, 1 + plasticGrain() * 2);
   }
   ```
   Um micro-padrão semeado diferente por álbum faz o plástico moldado ler como material, não como cor chapada perfeita.
5. **Placa escura**: `const plateM = w * 0.032; const plateH = h * 0.52;` → `roundRect(ctx, plateM, plateM, w - plateM * 2, plateH - plateM, w * 0.022)`, `ctx.fillStyle = mix(shell, '#000000', 0.72); ctx.fill();`
6. **Etiqueta "SIDE A"**: `const tagW = w * 0.1; const tagH = plateH * 0.4; const tagX = plateM * 2.4; const tagY = plateM * 2.4;` → `roundRect(ctx, tagX, tagY, tagW, tagH, w * 0.01)`, `ctx.strokeStyle = 'rgba(255,255,255,.55)'; ctx.lineWidth = w * 0.004; ctx.stroke();` Depois `ctx.fillStyle = '#fff'; ctx.textAlign = 'center'; ctx.textBaseline = 'alphabetic';` `ctx.font = `700 ${Math.round(h * 0.03)}px Arial, sans-serif`` e `ctx.fillText('SIDE', tagX + tagW / 2, tagY + tagH * 0.42);` seguido de `ctx.font = `700 ${Math.round(h * 0.06)}px Georgia, serif`` e `ctx.fillText('A', tagX + tagW / 2, tagY + tagH * 0.92);`
7. **Geometria da foto e largura útil do texto** (calculadas antes de desenhar o texto):
   ```js
   const photoM = plateM * 1.4;
   const photoSize = plateH - photoM * 2;
   const photoX = w - plateM * 2.4 - photoSize;
   const photoY = photoM;
   const textMaxWidth = coverImage
   	? photoX - (tagX + tagW) - plateM * 1.8
   	: w - tagX - tagW - plateM * 3.4;
   ```
   A foto fica no canto superior direito da placa, como os encartes prensados imprimiam a foto da banda ao lado do bloco de título.
8. **Bloco título/artista**: `ctx.textAlign = 'left'; ctx.fillStyle = accent;` e
   ```js
   const titleSize = Math.min(h * 0.09, textMaxWidth / Math.max((album.title || '').length, 6) * 1.7);
   ```
   `ctx.font = `800 ${Math.round(titleSize)}px Georgia, serif`;` `ctx.fillText((album.title || '').toUpperCase(), tagX + tagW + plateM * 1.4, tagY + tagH * 0.62, textMaxWidth);` Em seguida `ctx.fillStyle = 'rgba(255,255,255,.82)'; ctx.font = `italic ${Math.round(h * 0.04)}px Georgia, serif`; ctx.fillText(album.artist || '', tagX + tagW + plateM * 1.4, tagY + tagH * 0.96, textMaxWidth);`
9. **Foto quadrada da capa** (somente se `coverImage`): três passes.
   - Sombra: `ctx.save(); ctx.shadowColor = 'rgba(0,0,0,.36)'; ctx.shadowBlur = w * 0.012; ctx.shadowOffsetY = h * 0.008;` `roundRect(ctx, photoX, photoY, photoSize, photoSize, w * 0.008); ctx.fillStyle = 'rgba(255,255,255,.16)'; ctx.fill(); ctx.restore();`
   - Imagem: `ctx.save(); roundRect(ctx, photoX, photoY, photoSize, photoSize, w * 0.008); ctx.clip(); drawImageCover(ctx, coverImage, photoX, photoY, photoSize, photoSize); ctx.restore();`
   - Borda dupla: `ctx.strokeStyle = 'rgba(255,255,255,.48)'; ctx.lineWidth = w * 0.0025;` no mesmo `roundRect(..., w * 0.008)` e `stroke()`; depois `ctx.strokeStyle = 'rgba(0,0,0,.28)'; ctx.lineWidth = w * 0.0015;` num `roundRect(ctx, photoX + w * 0.006, photoY + h * 0.006, photoSize - w * 0.012, photoSize - h * 0.012, w * 0.006)` e `stroke()`.
10. **Três linhas pautadas** (área "manuscrita"): `ctx.strokeStyle = 'rgba(255,255,255,.18)'; ctx.lineWidth = w * 0.0025;`
    ```js
    const lineStartX = tagX + tagW + plateM * 1.4;
    const lineEndX = coverImage ? photoX - photoM * 0.55 : w - plateM * 2.4;
    const lineStartY = tagY + tagH + h * 0.035;
    for (let i = 0; i < 3; i += 1) {
    	const ly = lineStartY + i * (h * 0.04);
    	ctx.beginPath();
    	ctx.moveTo(lineStartX, ly);
    	ctx.lineTo(lineEndX, ly);
    	ctx.stroke();
    }
    ```
11. **Janela da fita**: `const winW = w * 0.7; const winH = h * 0.19; const winX = (w - winW) / 2; const winY = plateH + h * 0.045;` → `roundRect(ctx, winX, winY, winW, winH, h * 0.02); ctx.fillStyle = '#0b0a09'; ctx.fill();` depois `ctx.strokeStyle = 'rgba(255,255,255,.16)'; ctx.lineWidth = h * 0.005;` e remonte o mesmo `roundRect` antes de `ctx.stroke()`. Degradê marrom da fita magnética: `ctx.createLinearGradient(winX, 0, winX + winW, 0)` com `0 → 'rgba(120,86,52,.55)'`, `0.5 → 'rgba(60,44,30,.3)'`, `1 → 'rgba(120,86,52,.55)'`, preenchido em `ctx.fillRect(winX + winW * 0.08, winY + winH * 0.42, winW * 0.84, winH * 0.16)`.
12. **Carretéis integrados (LOD)**: `const integratedReelColor = reelTint(shell);` e duas chamadas: `drawIntegratedReel(ctx, winX + winW * 0.27, winY + winH * 0.5, winH * 0.34, integratedReelColor)` e `drawIntegratedReel(ctx, winX + winW * 0.73, winY + winH * 0.5, winH * 0.34, integratedReelColor)`.
13. **Selos "HIGH QUALITY" / "STEREO"**: `ctx.fillStyle = 'rgba(255,255,255,.85)'; ctx.textAlign = 'left'; ctx.font = `700 ${Math.round(h * 0.032)}px Arial, sans-serif`; ctx.fillText('HIGH QUALITY', winX, winY + winH + h * 0.05);` depois `ctx.textAlign = 'right'; ctx.fillText('STEREO', winX + winW, winY + winH + h * 0.05); ctx.textAlign = 'left';`
14. **Três pés inferiores + faixa de base**: `const footY = h * 0.86; ctx.fillStyle = mix(shell, '#000000', 0.35);` e `[0.1, 0.4, 0.7].forEach((f) => { roundRect(ctx, w * f, footY, w * 0.2, h * 0.1, h * 0.018); ctx.fill(); });` Em seguida `ctx.fillStyle = mix(shell, '#000000', 0.55); ctx.fillRect(0, h * 0.965, w, h * 0.035);`
15. `ctx.restore()` — fim do clip.
16. **Borda externa**: `roundRect(ctx, 0, 0, w, h, r); ctx.strokeStyle = 'rgba(0,0,0,.45)'; ctx.lineWidth = w * 0.006; ctx.stroke();`
17. **Quatro parafusos** (desenhados fora do clip, por último):
    ```js
    const screwR = w * 0.016;
    [[w * 0.045, h * 0.045], [w * 0.955, h * 0.045], [w * 0.045, h * 0.955], [w * 0.955, h * 0.955]].forEach(([sx, sy]) => {
    	ctx.beginPath();
    	ctx.arc(sx, sy, screwR, 0, Math.PI * 2);
    	const g = ctx.createRadialGradient(sx - screwR * 0.3, sy - screwR * 0.3, screwR * 0.1, sx, sy, screwR);
    	g.addColorStop(0, 'rgba(255,255,255,.5)');
    	g.addColorStop(1, 'rgba(0,0,0,.6)');
    	ctx.fillStyle = g;
    	ctx.fill();
    	ctx.strokeStyle = 'rgba(0,0,0,.5)';
    	ctx.lineWidth = screwR * 0.22;
    	ctx.beginPath();
    	ctx.moveTo(sx - screwR * 0.55, sy);
    	ctx.lineTo(sx + screwR * 0.55, sy);
    	ctx.moveTo(sx, sy - screwR * 0.55);
    	ctx.lineTo(sx, sy + screwR * 0.55);
    	ctx.stroke();
    });
    ```
    O degradê radial com centro deslocado para cima e à esquerda dá a cabeça metálica abaulada; as duas linhas cruzadas são a fenda Phillips.
18. Retorne `new CanvasTexture(canvas)` com `colorSpace = SRGBColorSpace` e `anisotropy = 8`.

---

#### 8. Geometrias das peças internas

```js
function createToothedRingGeometry(radius, innerRadius, depth, teeth = 12) {
	const shape = new Shape();
	const points = teeth * 4;
	for (let i = 0; i <= points; i += 1) {
		const angle = (i / points) * Math.PI * 2;
		const phase = i % 4;
		const ring = phase === 1 || phase === 2 ? radius : radius * 0.76;
		const x = Math.cos(angle) * ring;
		const y = Math.sin(angle) * ring;
		if (i === 0) shape.moveTo(x, y);
		else shape.lineTo(x, y);
	}
	const hole = new Path();
	hole.absarc(0, 0, innerRadius, 0, Math.PI * 2, true);
	shape.holes.push(hole);
	const geometry = new ExtrudeGeometry(shape, {
		depth,
		bevelEnabled: true,
		bevelSegments: 2,
		bevelSize: 0.004,
		bevelThickness: 0.003,
		curveSegments: 3,
	});
	geometry.center();
	return geometry;
}

function createRingGeometry(outerRadius, innerRadius, depth) {
	const shape = new Shape();
	shape.absarc(0, 0, outerRadius, 0, Math.PI * 2, false);
	const hole = new Path();
	hole.absarc(0, 0, innerRadius, 0, Math.PI * 2, true);
	shape.holes.push(hole);
	const geometry = new ExtrudeGeometry(shape, {
		depth,
		bevelEnabled: true,
		bevelSegments: 2,
		bevelSize: 0.003,
		bevelThickness: 0.002,
		curveSegments: 32,
	});
	geometry.center();
	return geometry;
}
```

O anel dentado alterna o raio a cada 4 pontos: nas fases 1 e 2 usa `radius`, nas fases 0 e 3 usa `radius * 0.76`, gerando 12 dentes trapezoidais. O furo central é um `Path.absarc` no sentido horário (`true`) empurrado em `shape.holes`, o que faz o carretel ser genuinamente vazado — não uma engrenagem sólida pousada sobre o cassete. Ambas as geometrias são extrudadas em `+Z` local e depois centradas com `geometry.center()`, o que é o que permite girá-las em torno do próprio eixo.

Dentro de `createTapeShelf`, antes do laço de álbuns, crie as peças **compartilhadas** (uma instância só, reutilizada por todas as fitas):

```js
const reelGeometry = createToothedRingGeometry(REEL_RADIUS * 0.92, REEL_RADIUS * 0.32, REEL_DEPTH, 12);
const apertureGeometry = createRingGeometry(REEL_RADIUS * 1.12, REEL_RADIUS * 0.94, 0.008);
const apertureMaterial = new MeshPhysicalMaterial({
	color: '#11100f',
	roughness: 0.46,
	metalness: 0.12,
	clearcoat: 0.32,
	clearcoatRoughness: 0.18,
});
const cavityGeometry = new CylinderGeometry(REEL_RADIUS * 0.9, REEL_RADIUS * 0.9, REEL_CAVITY_DEPTH, 32);
const cavityMaterial = new MeshPhysicalMaterial({ color: '#080706', roughness: 0.7, metalness: 0.02 });
const windowGeometry = new RoundedBoxGeometry(WINDOW_WIDTH, 0.006, WINDOW_DEPTH, 3, 0.003);
const windowMaterial = new MeshPhysicalMaterial({
	color: '#090807',
	roughness: 0.28,
	metalness: 0.05,
	clearcoat: 0.7,
	clearcoatRoughness: 0.12,
});
const tapeStripGeometry = new RoundedBoxGeometry(WINDOW_WIDTH * 0.82, 0.004, 0.055, 2, 0.002);
const tapeStripMaterial = new MeshPhysicalMaterial({ color: '#60432a', roughness: 0.58, metalness: 0.04 });
const glassGeometry = new RoundedBoxGeometry(WINDOW_WIDTH * 0.92, 0.006, WINDOW_DEPTH * 0.72, 3, 0.0025);
const glassMaterial = new MeshPhysicalMaterial({
	color: '#ffffff',
	roughness: 0.015,
	metalness: 0,
	transmission: 0.9,
	thickness: 0.008,
	ior: 1.49,
	attenuationColor: '#eef5f2',
	attenuationDistance: 0.8,
	transparent: false,
	opacity: 1,
	depthWrite: true,
	clearcoat: 0.38,
	clearcoatRoughness: 0.025,
});
const cableSocketGeometry = new CylinderGeometry(0.083, 0.083, 0.016, 24);
const cableSocketMaterial = new MeshPhysicalMaterial({
	color: '#070707',
	roughness: 0.38,
	metalness: 0.38,
	clearcoat: 0.24,
});
const cablePlugGeometry = new RoundedBoxGeometry(0.22, 0.19, 0.175, 3, 0.03);
const cablePlugMaterial = new MeshPhysicalMaterial({
	color: '#efede7',
	roughness: 0.25,
	metalness: 0.02,
	clearcoat: 0.44,
	clearcoatRoughness: 0.16,
});
```

Notas obrigatórias, que devem virar comentários no código: o carretel é um anel de raio externo `REEL_RADIUS * 0.92` e furo `REEL_RADIUS * 0.32`; o aro (aperture) vai de `REEL_RADIUS * 0.94` a `REEL_RADIUS * 1.12`, deixando uma pequena folga radial em relação aos dentes para que os chanfros coplanares nunca disputem os mesmos pixels; a cavidade é um cilindro de raio `REEL_RADIUS * 0.9` e altura `REEL_CAVITY_DEPTH`. O vidro acrílico usa `transmission: 0.9` com `ior: 1.49` (índice de refração do PMMA real) e `attenuationColor: '#eef5f2'` para o leve tom esverdeado do acrílico grosso — e por isso `transparent` fica **false** com `depthWrite: true`: em `MeshPhysicalMaterial` a transmissão é resolvida por refração no buffer de transmissão, não por blending alfa, e marcar `transparent: true` aqui quebraria a ordenação de profundidade contra o mecanismo interno.

---

#### 9. Montagem de cada fita (o `albums.map`)

A montagem acontece dentro de `const spines = albums.map((album, index) => { ... });`, que retorna o `Group` externo de cada fita. Para cada `album`, `index`:

1. **Carcaça**: `new RoundedBoxGeometry(SPINE_WIDTH, SPINE_HEIGHT, SPINE_DEPTH, SHELL_SEGMENTS, SHELL_RADIUS)`. Um único volume arredondado para a carcaça inteira mantém o mesmo recorte em todas as faces, evitando a aparência de chapas montadas separadamente.
2. **Mapas procedurais por álbum**:
   ```js
   const plasticMaps = createSurfaceMaps(`${album.id || album.title}-${album.color || 'shell'}-plastic`);
   const paperMaps = createSurfaceMaps(`${album.id || album.title}-paper`, { paper: true });
   ```
3. **Materiais** (todos `MeshPhysicalMaterial`, valores exatos):
   ```js
   const reelMaterial = new MeshPhysicalMaterial({
   	color: reelTint(album.color),
   	roughness: 0.42,
   	metalness: 0.2,
   	clearcoat: 0.3,
   	clearcoatRoughness: 0.2,
   });
   const sideMaterial = new MeshPhysicalMaterial({
   	color: album.color || '#2a2622',
   	roughness: 0.34,
   	roughnessMap: plasticMaps.roughnessMap,
   	normalMap: plasticMaps.normalMap,
   	normalScale: new Vector2(0.045, 0.045),
   	metalness: 0.02,
   	clearcoat: 0.65,
   	clearcoatRoughness: 0.18,
   	reflectivity: 0.52,
   	transparent: true,
   });
   const labelMaterial = new MeshPhysicalMaterial({
   	map: drawLabel(album),
   	roughness: 0.9,
   	roughnessMap: paperMaps.roughnessMap,
   	normalMap: paperMaps.normalMap,
   	normalScale: new Vector2(0.055, 0.055),
   	metalness: 0,
   	clearcoat: 0.03,
   	clearcoatRoughness: 0.9,
   	transparent: true,
   });
   const faceMaterial = new MeshPhysicalMaterial({
   	map: drawCassetteFace(album),
   	roughness: 0.38,
   	roughnessMap: plasticMaps.roughnessMap,
   	normalMap: plasticMaps.normalMap,
   	normalScale: new Vector2(0.035, 0.035),
   	metalness: 0.015,
   	clearcoat: 0.58,
   	clearcoatRoughness: 0.16,
   	transparent: true,
   });
   ```
   As três superfícies visíveis são `transparent: true` porque um prompt posterior vai animar `material.opacity` para dissolver as fitas não focadas. O rótulo é papel fosco (`roughness 0.9`, `clearcoat 0.03`, `clearcoatRoughness 0.9`); a carcaça e a face são plástico injetado brilhante (clearcoat alto, normalScale baixíssimo — o relevo é micro-textura, não relevo real).
4. **Ordem dos 6 materiais**: a ordem de faces de uma `BoxGeometry`/`RoundedBoxGeometry` no Three.js é `[+x, -x, +y, -y, +z, -z]`. Portanto:
   ```js
   const materials = [sideMaterial, sideMaterial, faceMaterial, sideMaterial, labelMaterial, sideMaterial];
   const mesh = new Mesh(geometry, materials);
   mesh.userData.albumIndex = index;
   ```
   Essa ordem importa: o **topo** (`+y`) carrega a face impressa do cassete e a **lombada** (`+z`) carrega o rótulo. Inclinar o grupo no eixo X traz a face de topo para a câmera; se a face impressa estivesse em `+x`, a fita giraria como uma porta giratória em vez de tombar para frente. Os quatro índices restantes usam o mesmo `sideMaterial` compartilhado (uma única instância, não quatro cópias).
5. **Peças filhas do `mesh`** (todas adicionadas com `mesh.add(...)`, portanto em coordenadas locais da carcaça):
   ```js
   const windowMesh = new Mesh(windowGeometry, windowMaterial);
   windowMesh.position.set(0, SPINE_HEIGHT / 2 + 0.0005, REEL_OFFSET_Z);
   mesh.add(windowMesh);

   const tapeStrip = new Mesh(tapeStripGeometry, tapeStripMaterial);
   tapeStrip.position.set(0, REEL_Y + 0.0025, REEL_OFFSET_Z);
   mesh.add(tapeStrip);

   const glassMesh = new Mesh(glassGeometry, glassMaterial);
   glassMesh.position.set(0, REEL_Y + 0.009, REEL_OFFSET_Z);
   mesh.add(glassMesh);
   ```
   A fita magnética é a camada de fundo da janela; os carretéis ficam acima dela e continuam visivelmente embutidos em vez de ocultados. O acrílico é assentado bem perto das bordas dos carretéis para não haver folga de ar visível entre o mecanismo interno e a tampa transparente.
6. **Os dois conjuntos de carretel**, construídos como abertura rebaixada — cavidade escura embaixo, aro preto moldado, anel dentado claro e vazado girando ao redor da abertura; nada sólido se projeta para fora da face:
   ```js
   const cavities = [];
   const apertures = [];
   const reelHolders = [];
   const reels = [-REEL_OFFSET_X, REEL_OFFSET_X].map((x) => {
   	const cavity = new Mesh(cavityGeometry, cavityMaterial);
   	cavity.position.set(x, REEL_Y - 0.003, REEL_OFFSET_Z);
   	mesh.add(cavity);
   	cavities.push(cavity);
   	const aperture = new Mesh(apertureGeometry, apertureMaterial);
   	const apertureHolder = new Group();
   	apertureHolder.rotation.x = -Math.PI / 2;
   	apertureHolder.position.set(x, REEL_Y + 0.002, REEL_OFFSET_Z);
   	apertureHolder.add(aperture);
   	mesh.add(apertureHolder);
   	apertures.push(apertureHolder);
   	const reelMesh = new Mesh(reelGeometry, reelMaterial);
   	const reelHolder = new Group();
   	reelHolder.rotation.x = -Math.PI / 2;
   	reelHolder.position.set(x, REEL_Y + 0.003, REEL_OFFSET_Z);
   	reelHolder.add(reelMesh);
   	mesh.add(reelHolder);
   	reelHolders.push(reelHolder);
   	return reelMesh;
   });
   ```
   Note que a cavidade (cilindro do Three.js, cujo eixo já é Y) **não** recebe rotação, enquanto aro e carretel — extrudados no plano XY local — recebem `rotation.x = -Math.PI / 2` no seu `Group` pai para tombarem sobre a face de topo. O `map` retorna os `reelMesh` (os discos), não os holders.
7. **Grupo externo, socket, plugue e âncora do cabo**:
   ```js
   const group = new Group();
   group.add(mesh);
   const cableSocket = new Mesh(cableSocketGeometry, cableSocketMaterial);
   cableSocket.rotation.z = Math.PI / 2;
   cableSocket.position.set(CABLE_OUTLET_X + 0.002, CABLE_OUTLET_Y, CABLE_OUTLET_Z);
   mesh.add(cableSocket);
   const cablePlug = new Mesh(cablePlugGeometry, cablePlugMaterial);
   cablePlug.position.set(CABLE_OUTLET_X + 0.108, CABLE_OUTLET_Y, CABLE_OUTLET_Z);
   mesh.add(cablePlug);
   const cableAnchor = new Group();
   cableAnchor.position.set(CABLE_OUTLET_X + 0.23, CABLE_OUTLET_Y, CABLE_OUTLET_Z);
   mesh.add(cableAnchor);
   ```
   O `rotation.z = Math.PI / 2` deita o cilindro do socket para que seu eixo aponte em X, ou seja, para fora da aresta direita da carcaça — uma pequena saída rebaixada faz a conexão do cabo parecer embutida no cassete em vez de simplesmente terminar em cima do objeto. O `cableAnchor` é um `Group` vazio, sem geometria, posicionado na ponta do plugue branco rígido (`CABLE_OUTLET_X + 0.23`): é dali que o cabo flexível (outro prompt) vai nascer, o que faz a ligação com o cassete ler como física.
8. **Posicionamento e `userData`**. Antes do laço, calcule o layout:
   ```js
   const isShelfLayout = layout === 'shelf';
   const totalHeight = albums.length * SPINE_HEIGHT + Math.max(albums.length - 1, 0) * GAP;
   const startY = totalHeight / 2 - SPINE_HEIGHT / 2;
   const shelfGap = 0.16;
   const shelfWidth = albums.length * SPINE_HEIGHT + Math.max(albums.length - 1, 0) * shelfGap;
   ```
   E por fita:
   ```js
   const baseY = isShelfLayout ? -0.35 + ((index % 3) - 1) * 0.025 : startY - index * (SPINE_HEIGHT + GAP);
   const baseX = isShelfLayout ? -shelfWidth / 2 + SPINE_HEIGHT / 2 + index * (SPINE_HEIGHT + shelfGap) : 0;
   group.position.set(baseX, baseY, 0);
   group.rotation.z = isShelfLayout ? Math.PI / 2 : 0;
   group.userData.baseX = baseX;
   group.userData.baseY = baseY;
   group.userData.albumIndex = index;
   group.userData.materials = [...materials];
   group.userData.reels = reels;
   group.userData.cableAnchor = cableAnchor;
   group.userData.detailParts = [windowMesh, tapeStrip, glassMesh, cableSocket, cablePlug, ...cavities, ...apertures, ...reelHolders, ...reels];
   group.userData.detailParts.forEach((part) => { part.visible = false; });
   group.userData.opacity = 1;
   scene.add(group);
   return group;
   ```
   No layout `'shelf'` as fitas ficam em pé lado a lado (girada 90° em Z) com uma leve variação de altura em ciclos de 3 (`((index % 3) - 1) * 0.025`), como caixas encostadas numa prateleira. **Todas as `detailParts` começam invisíveis**: no modo coleção, o LOD assado na textura é o que aparece; um prompt posterior liga `part.visible` apenas na fita focada. Note que `detailParts` inclui tanto os `reelHolders` quanto os `reels` dentro deles — a redundância é intencional e inofensiva.

---

#### 10. Renderer, cena e iluminação

Dentro de `createTapeShelf`, antes de tudo:

```js
let destroyed = false;
const scene = new Scene();
const camera = new PerspectiveCamera(36, 1, 0.1, 100);
const renderer = new WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'high-performance' });
renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 1.5));
renderer.outputColorSpace = SRGBColorSpace;
renderer.transmissionResolutionScale = 0.45;
container.appendChild(renderer.domElement);
renderer.domElement.style.display = 'block';
renderer.domElement.style.width = '100%';
renderer.domElement.style.height = '100%';

scene.add(new AmbientLight(0xffffff, 0.6));
const key = new DirectionalLight(0xfff3e0, 1.15);
key.position.set(-3, 6, 6);
scene.add(key);
const fill = new DirectionalLight(0xbcd4ff, 0.35);
fill.position.set(4, -2, -4);
scene.add(fill);
const hemisphere = new HemisphereLight(0xffe8c8, 0x18202b, 0.42);
hemisphere.position.set(0, 5, 0);
scene.add(hemisphere);
```

`alpha: true` porque o fundo é desenhado por outra camada. `transmissionResolutionScale = 0.45` existe porque a transmissão física é reservada à fita selecionada: um buffer moderado mantém o acrílico legível sem re-renderizar a estante inteira em resolução quase nativa de Retina a cada quadro de scroll. O `setPixelRatio` limitado a 1.5 é o outro lado da mesma economia. A key é quente (`#fff3e0`) vindo de cima-esquerda-frente; a fill é fria (`#bcd4ff`) vindo de baixo-direita-trás, o que separa a carcaça do fundo pelas bordas; o hemisférico soma um céu quente `0xffe8c8` sobre chão azul-escuro `0x18202b`.

Adicione também `const raycaster = new Raycaster(); const pointer = new Vector2(); const cableWorldPoint = new Vector3();` e um `const clock = new Clock();` — o raycaster e o pointer serão usados pelo prompt de interação, o `cableWorldPoint` por `getFocusedCableAnchor()`, e o clock pelo laço de animação.

Redimensionamento (implemente literalmente, é o que mantém a fita sem distorção de aspecto):

```js
function resize() {
	const { clientWidth, clientHeight } = container;
	if (!clientWidth || !clientHeight) return;
	renderer.setSize(clientWidth, clientHeight, false);
	camera.aspect = clientWidth / clientHeight;
	camera.updateProjectionMatrix();
}

const resizeObserver = new ResizeObserver(resize);
resizeObserver.observe(container);
resize();
```

O terceiro argumento `false` em `setSize` impede o Three.js de escrever estilos inline no canvas, já que a largura/altura CSS estão fixadas em `100%`.

Laço de animação: defina `function animate() { ... }`, coloque nele a lógica de giro dos carretéis da seção 11 (iterando `spines.forEach((group) => { const index = group.userData.albumIndex; ... })`), termine sempre com `renderer.render(scene, camera);` e instale-o com `renderer.setAnimationLoop(animate);` logo após a definição.

---

#### 11. Giro dos carretéis

Guarde `let playingIndex = -1; let isPlaying = false;` no escopo da função. Dentro do laço `renderer.setAnimationLoop(...)`, com `const delta = Math.min(clock.getDelta(), 0.05);`, para cada grupo:

```js
if (index === playingIndex && isPlaying) {
	group.userData.reels.forEach((reel) => { reel.rotation.z -= REEL_SPIN_SPEED * delta * 60; });
}
```

Comente a razão: a geometria do disco é construída achatada no seu próprio plano XY local (extrudada ao longo de Z) e só é tombada sobre a face de topo do cassete pela rotação fixa de −90° em X do `reelHolder`. Girar o **disco** em torno do seu **próprio Z local** — antes de o tilt do holder ser aplicado — é o que o mantém deitado e girando no lugar; girar X ou Y aqui o faria cambalear. O fator `delta * 60` normaliza a velocidade para "por quadro a 60 fps", tornando o giro independente da taxa de atualização real; o sinal negativo faz os carretéis girarem no sentido de rebobinar visualmente para a esquerda.

O método público correspondente é:

```js
setPlayback(index, playing) {
	playingIndex = index;
	isPlaying = playing;
},
```

---

#### 12. Carregamento assíncrono da capa

Ainda dentro do `albums.map`, logo após criar `faceMaterial`:

```js
const coverImage = new Image();
coverImage.onload = () => {
	const nextMap = drawCassetteFace(album, coverImage);
	const nextLabelMap = drawLabel(album, coverImage);
	if (destroyed) {
		nextMap.dispose();
		nextLabelMap.dispose();
		return;
	}
	faceMaterial.map?.dispose();
	faceMaterial.map = nextMap;
	faceMaterial.needsUpdate = true;
	labelMaterial.map?.dispose();
	labelMaterial.map = nextLabelMap;
	labelMaterial.needsUpdate = true;
};
if (album.cover) coverImage.src = album.cover;
```

Ou seja: as duas texturas são desenhadas **primeiro sem imagem** (com o degradê de fallback e a inicial do título no rótulo, e sem foto na face — o que muda a largura útil do texto via `textMaxWidth` e o fim das linhas pautadas via `lineEndX`), a fita já aparece completa, e quando a capa carrega ambas são redesenhadas com a foto e substituídas. A guarda `destroyed` evita reatribuir mapas a materiais já descartados e faz `dispose()` nas texturas recém-criadas; o `dispose()` no mapa antigo antes da troca evita vazamento de textura na GPU. `src` só é atribuído se `album.cover` existir.

---

#### 13. Métodos públicos e `destroy()`

`getFocusedCableAnchor()` projeta a âncora do cabo da fita focada para coordenadas de tela do documento:

```js
getFocusedCableAnchor() {
	if (mode !== 'detail' || focusIndex < 0) return null;
	const anchor = spines[focusIndex]?.userData.cableAnchor;
	if (!anchor) return null;
	const point = anchor.getWorldPosition(cableWorldPoint).project(camera);
	const rect = renderer.domElement.getBoundingClientRect();
	return {
		x: rect.left + (point.x + 1) * 0.5 * rect.width,
		y: rect.top + (1 - point.y) * 0.5 * rect.height,
	};
},
```

As variáveis de estado necessárias, declaradas no escopo da função: `let mode = 'list'; let focusIndex = -1; let hoveredIndex = -1; let scrollProgress = 0; let isDragging = false; let dragPointerId = null; let dragStart = { x: 0, y: 0 }; let dragRotation = { x: 0, y: 0 }; let playingIndex = -1; let isPlaying = false;`. Os outros três métodos de estado ficam exatamente assim já neste prompt (a leitura desses valores pela câmera vem depois):

```js
setScroll(progress) {
	scrollProgress = Math.min(Math.max(progress, 0), 1);
},
enter(index) {
	mode = 'detail';
	focusIndex = index;
	hoveredIndex = -1;
	isDragging = false;
	dragPointerId = null;
	dragRotation = { x: 0, y: 0 };
	renderer.domElement.style.cursor = 'grab';
},
exit() {
	mode = 'list';
	focusIndex = -1;
},
```

`destroy()` precisa limpar tudo, sem descartar a mesma coisa duas vezes (geometrias e materiais são compartilhados entre fitas):

```js
destroy() {
	destroyed = true;
	renderer.setAnimationLoop(null);
	resizeObserver.disconnect();
	// remova aqui todos os listeners de ponteiro/clique registrados no canvas
	const geometries = new Set();
	const materials = new Set();
	const textures = new Set();
	scene.traverse((object) => {
		if (object.geometry && !geometries.has(object.geometry)) {
			object.geometry.dispose();
			geometries.add(object.geometry);
		}
		const objectMaterials = Array.isArray(object.material) ? object.material : [object.material];
		objectMaterials.forEach((material) => {
			if (!material || materials.has(material)) return;
			for (const key in material) {
				const value = material[key];
				if (value?.isTexture && !textures.has(value)) {
					value.dispose();
					textures.add(value);
				}
			}
			material.dispose();
			materials.add(material);
		});
	});
	renderer.dispose();
	renderer.forceContextLoss?.();
	container.removeChild(renderer.domElement);
},
```

A varredura genérica `for (const key in material)` testando `value?.isTexture` é deliberada: ela pega `map`, `roughnessMap` e `normalMap` sem precisar listá-los, então continua correta se um mapa novo for adicionado depois. Os três `Set` garantem um único `dispose()` por recurso compartilhado.

---

**Resumo do que deve existir ao final deste prompt:** o arquivo `src/scripts/tape-shelf.js` com as constantes, `mix`, `seededRandom`, `fract`, `createValueNoise`, `fbm`, `createSurfaceMaps`, `createToothedRingGeometry`, `createRingGeometry`, `luminance`, `reelTint`, `labelBackground`, `labelAccent`, `drawLabel`, `roundRect`, `drawImageCover`, `drawIntegratedReel`, `drawCassetteFace` e `createTapeShelf` exportada, montando cena, luzes, renderer, geometrias/materiais compartilhados, o array `spines` de grupos completos com `userData`, o laço de animação girando os carretéis e o objeto de retorno com os seis métodos do contrato. Não adicione bibliotecas além de `three`, não use módulos de pós-processamento, não gere arquivos de textura em disco — todas as texturas são procedurais em `<canvas>` em tempo de execução.
`````

Interface & Câmera

## Prompt 3 — Tela de Coleção: Pilha Vertical de Fitas

Navegação na estante de fitas: câmera em perspectiva, scroll suave com interpolação contínua (lerp), seleção por Raycast e trilho lateral de progresso.

1. 

  Prompt de interface

#### Tela de Coleção: Pilha Vertical 3D

  Criação do index.astro com container WebGL, topbar, trilho lateral de navegação e integração do loop de animação com hover e clique nas fitas.

  

  

  Prompt de Código

  

`````
# Prompt 3 — Tela de coleção: a pilha vertical de fitas

O projeto **Spotify 3D** já existe com a fundação do prompt 1 (Astro, `three`, `src/layouts/Layout.astro`, `src/data/albums.json` com 8 álbuns, tema global `#201819`/`#f1eadf`, fonte mono padrão, variável `--tint`) e com o módulo do prompt 2, `src/scripts/tape-shelf.js`, que exporta:

```js
createTapeShelf({ container, albums, onSelect, layout = 'stack' })
```

e devolve um objeto com os métodos `setScroll(progress)`, `setPlayback(index, playing)`, `enter(index)`, `exit()`, `getFocusedCableAnchor()` e `destroy()`. Dentro dele já existem as constantes da fita: `SPINE_WIDTH = 4.25`, `SPINE_HEIGHT = 0.52`, `SPINE_DEPTH = SPINE_WIDTH / 1.56`.

Sua tarefa agora é a **primeira tela**: a coleção — uma pilha vertical de fitas cassete que o usuário percorre rolando a página. Escreva tudo em português do Brasil.

---

#### 1. Disposição das fitas no espaço 3D

Dentro de `createTapeShelf`, com `layout = 'stack'` (o padrão), calcule o empilhamento vertical:

```js
const isShelfLayout = layout === 'shelf';
const GAP = 0.4;                                  // constante de módulo
const totalHeight = albums.length * SPINE_HEIGHT + Math.max(albums.length - 1, 0) * GAP;
const startY = totalHeight / 2 - SPINE_HEIGHT / 2;
```

Cada fita é um `Group` (contendo o mesh do casco) posicionado em:

```js
const baseY = isShelfLayout ? -0.35 + ((index % 3) - 1) * 0.025 : startY - index * (SPINE_HEIGHT + GAP);
const baseX = isShelfLayout ? /* ...prompt 9... */ : 0;
group.position.set(baseX, baseY, 0);
group.rotation.z = isShelfLayout ? Math.PI / 2 : 0;
group.userData.baseX = baseX;
group.userData.baseY = baseY;
group.userData.albumIndex = index;
```

No layout `stack`, portanto: `baseX = 0`, `rotation.z = 0`, e as fitas descem de `startY` (o topo da pilha, álbum de índice 0) para baixo com passo `SPINE_HEIGHT + GAP = 0.92`. Com 8 álbuns, `totalHeight = 8*0.52 + 7*0.4 = 6.96` e `startY = 3.22`.

Guarde também:

```js
const scrollSpan = isShelfLayout ? 0 : Math.max(totalHeight - SPINE_HEIGHT, 0);
```

`scrollSpan` (6.44 com 8 álbuns) é a distância que a câmera percorre do topo ao fim da pilha.

#### 2. Câmera e a inclinação de pilha de livros

```js
const camera = new PerspectiveCamera(36, 1, 0.1, 100);
...
const CAMERA = {
    list: isShelfLayout ? { position: [0, 0, 10.4], fov: 32 } : { position: [0, 0, 9.6], fov: 32 },
    detail: { position: [0, 0.05, 10.8], fov: 36 },
};
camera.position.set(...CAMERA.list.position);
```

O `PerspectiveCamera` nasce com fov 36, mas o loop de animação interpola o fov até o alvo do modo atual — no modo `list` do layout `stack` isso é **fov 32, posição [0, 0, 9.6]**.

Duas constantes de módulo governam o olhar da coleção:

```js
// Inclinação fixa para baixo, aplicada à CÂMERA (não a cada fita) — é isso que
// revela continuamente uma fatia da face superior de cada fita enquanto você
// rola, do jeito que uma pilha de livros vista de cima faz.
const LIST_PITCH = -0.26;
// A câmera da lista olha para baixo para expor a face de cima das fitas. Sem
// esta compensação vertical, a primeira fita é projetada contra a borda
// superior da viewport em vez de começar no meio do quadro de abertura.
const LIST_CAMERA_OFFSET = 2.1;
```

**Por que o pitch vai na câmera e não em cada fita:** se cada `Group` fosse rotacionado em X, todas as fitas mostrariam a face superior com o *mesmo* ângulo, e o efeito seria o de peças isoladas tombadas, não o de uma pilha. Aplicando `-0.26 rad` (≈ -14,9°) à câmera, a perspectiva faz o ângulo aparente variar conforme a fita está acima, no centro ou abaixo do eixo óptico: as de cima mostram muito da face impressa, as do centro mostram uma fatia, as de baixo quase nada. É exatamente esse gradiente que produz a leitura de "pilha de livros" / lombadas empilhadas, e ele acompanha o scroll de graça, sem nenhum cálculo por item.

`LIST_CAMERA_OFFSET = 2.1` é somado ao Y da câmera **apenas** no layout `stack`: como a câmera olha para baixo, o centro do quadro cai abaixo do ponto para onde ela aponta; sem o offset a fita do topo nasceria colada na borda superior da tela.

#### 3. O loop de animação: alvos e interpolações

Use `renderer.setAnimationLoop(animate)` e um `Clock` do Three (`const delta = Math.min(clock.getDelta(), 0.05);`). O trecho de câmera do loop, literal:

```js
const camTarget = CAMERA[mode];
const listY = startY - scrollProgress * scrollSpan;
const targetY = mode === 'list' ? listY + (isShelfLayout ? 0 : LIST_CAMERA_OFFSET) : camTarget.position[1];
camera.position.x += (camTarget.position[0] - camera.position.x) * 0.1;
camera.position.y += (targetY - camera.position.y) * 0.12;
camera.position.z += (camTarget.position[2] - camera.position.z) * 0.1;
if (Math.abs(camera.fov - camTarget.fov) > 0.01) {
    camera.fov += (camTarget.fov - camera.fov) * 0.1;
    camera.updateProjectionMatrix();
}
const targetPitch = mode === 'list' && !isShelfLayout ? LIST_PITCH : 0;
camera.rotation.x += (targetPitch - camera.rotation.x) * 0.12;
```

Ou seja: **X e Z da câmera com fator 0.1, Y com 0.12, fov com 0.1 (e só chama `updateProjectionMatrix` quando a diferença passa de 0.01), pitch com 0.12.**

Depois, para cada `group` da pilha, os alvos do modo lista:

```js
const index = group.userData.albumIndex;
const isFocused = mode === 'detail' && index === focusIndex;
const isHover = mode === 'list' && index === hoveredIndex;
group.userData.detailParts.forEach((part) => { part.visible = isFocused; });

let targetRotY = 0;
let targetRotX = isHover ? -0.26 : 0;
let targetRotZ = isShelfLayout ? Math.PI / 2 : 0;
let targetZ = isHover ? 0.6 : 0;
let targetY = group.userData.baseY;
let targetX = group.userData.baseX || 0;
let targetScale = 1;
let targetOpacity = 1;

// (o bloco `if (mode === 'detail') { ... }` é assunto do prompt 4)

group.rotation.y += (targetRotY - group.rotation.y) * 0.12;
group.rotation.x += (targetRotX - group.rotation.x) * 0.16;
group.rotation.z += (targetRotZ - group.rotation.z) * 0.12;
group.position.z += (targetZ - group.position.z) * 0.14;
group.position.y += (targetY - group.position.y) * 0.14;
group.position.x += (targetX - group.position.x) * 0.14;
const nextScale = group.scale.x + (targetScale - group.scale.x) * 0.14;
group.scale.setScalar(nextScale);
group.userData.opacity += (targetOpacity - group.userData.opacity) * 0.14;
group.userData.materials.forEach((mat) => { mat.opacity = group.userData.opacity; });
```

**Tabela de fatores de lerp — decore e não invente outros:**

| alvo | fator |
| --- | --- |
| `camera.position.x` / `camera.position.z` / `camera.fov` | **0.1** |
| `camera.position.y` / `camera.rotation.x` (pitch) / `group.rotation.y` / `group.rotation.z` | **0.12** |
| `group.position.x` / `group.position.y` / `group.position.z` / `group.scale` / `group.userData.opacity` | **0.14** |
| `group.rotation.x` | **0.16** |

O `rotation.x` é o mais rápido (0.16) de propósito: é a rotação que muda mais visivelmente ao passar o mouse e ao deitar a fita no modo detalhe, e um lerp mais lento parece emperrado.

Repare que as fitas **não** repetem `LIST_PITCH` na sua própria rotação: `targetRotX` só sai de zero por causa do hover (`-0.26`, o mesmo valor numérico, aqui aplicado como um "levantar de tampa" da fita sob o cursor) ou do modo detalhe.

Ainda no fim do loop, mantenha o giro dos carretéis (`REEL_SPIN_SPEED = 0.045`) para o álbum em reprodução:

```js
if (index === playingIndex && isPlaying) {
    group.userData.reels.forEach((reel) => { reel.rotation.z -= REEL_SPIN_SPEED * delta * 60; });
}
```

E fecha com `renderer.render(scene, camera);`.

#### 4. Hover e clique (Raycaster)

Estado do módulo: `let mode = 'list'; let focusIndex = -1; let hoveredIndex = -1; let scrollProgress = 0;`

```js
const raycaster = new Raycaster();
const pointer = new Vector2();

function meshesFlat() {
    return spines.map((g) => g.children[0]);   // o mesh do casco é o 1º filho do Group
}

function pointerFromEvent(event) {
    const rect = renderer.domElement.getBoundingClientRect();
    pointer.x = ((event.clientX - rect.left) / rect.width) * 2 - 1;
    pointer.y = -((event.clientY - rect.top) / rect.height) * 2 + 1;
}

function pick(event) {
    pointerFromEvent(event);
    raycaster.setFromCamera(pointer, camera);
    const hits = raycaster.intersectObjects(meshesFlat(), false);
    return hits.length ? hits[0].object.userData.albumIndex : -1;
}
```

Atenção: o raycast usa **apenas** os meshes do casco, com `recursive = false`. As peças internas (janela, carretéis, plugue) não devem capturar o ponteiro. E o `albumIndex` é lido do `userData` do **mesh**, então ao construir a fita copie `albumIndex` tanto para o `Group` quanto para o mesh do casco.

```js
function handleMove(event) {
    if (mode === 'detail') { /* ...prompt 4... */ }
    const index = pick(event);
    hoveredIndex = index;
    renderer.domElement.style.cursor = index >= 0 ? 'pointer' : 'default';
}

function handleLeave() {
    if (isDragging) return;
    hoveredIndex = -1;
    renderer.domElement.style.cursor = 'default';
}

function handleClick(event) {
    if (mode !== 'list') return;
    const index = pick(event);
    if (index >= 0) onSelect?.(index);
}

renderer.domElement.addEventListener('pointermove', handleMove);
renderer.domElement.addEventListener('pointerleave', handleLeave);
renderer.domElement.addEventListener('pointerdown', handlePointerDown);
renderer.domElement.addEventListener('pointerup', handlePointerUp);
renderer.domElement.addEventListener('pointercancel', handlePointerUp);
renderer.domElement.addEventListener('click', handleClick);
```

Efeito de hover, portanto: `rotation.x → -0.26` (a fita inclina, mostrando a face impressa) e `position.z → 0.6` (avança na direção da câmera), ambos com os lerps da tabela acima; cursor vira `pointer`. Só **uma** fita fica em hover por vez (`hoveredIndex` é escalar). Clicar chama `onSelect(index)`, que a página liga a `openAlbum`.

#### 5. Métodos expostos usados por esta tela

```js
setScroll(progress) {
    scrollProgress = Math.min(Math.max(progress, 0), 1);
},
setPlayback(index, playing) {
    playingIndex = index;
    isPlaying = playing;
},
exit() {
    mode = 'list';
    focusIndex = -1;
},
```

`setScroll` recebe **0 = topo da pilha, 1 = fim da pilha** e apenas grava o valor com clamp; quem interpola é o loop.

#### 6. Redimensionamento

```js
function resize() {
    const { clientWidth, clientHeight } = container;
    if (!clientWidth || !clientHeight) return;
    renderer.setSize(clientWidth, clientHeight, false);
    camera.aspect = clientWidth / clientHeight;
    camera.updateProjectionMatrix();
}

const resizeObserver = new ResizeObserver(resize);
resizeObserver.observe(container);
resize();
```

Use `ResizeObserver` no **container**, não `window.resize`: o palco muda de tamanho quando a página alterna entre modo coleção e modo detalhe sem que a janela mude, e o observer pega os dois casos. O terceiro argumento `false` de `setSize` impede o Three de escrever `width`/`height` inline no canvas, deixando o CSS (`width: 100%; height: 100%`) no comando. O renderer é criado com `setPixelRatio(Math.min(window.devicePixelRatio || 1, 1.5))`, `alpha: true`, `antialias: true`.

O canvas é anexado com estilo inline `display: block; width: 100%; height: 100%`.

---

#### 7. `src/pages/index.astro` — marcação

Crie a página com este esqueleto. Os blocos `#detail-background`, `#cassette-cable` e o `<aside class="now-playing">` são apenas o contrato com os prompts 5, 6 e 7 — deixe a marcação exata indicada, o comportamento deles vem depois. O botão `#back-button` fica no HTML mas está `display: none` fora do modo detalhe.

```astro
---
import Layout from '../layouts/Layout.astro';
import library from '../data/albums.json';

const firstAlbum = library.albums[0];
const firstTrack = firstAlbum?.tracks[0];
---

<Layout title="Spotify 3D / arquivo de escuta">
	<div id="app" data-catalog={JSON.stringify(library)}>
		<div id="detail-background" aria-hidden="true">
			<canvas id="detail-background-canvas"></canvas>
		</div>
		<svg id="cassette-cable" aria-hidden="true">
			<path class="cable-shadow"></path>
			<path class="cable-main"></path>
		</svg>
		<header class="topbar">
			<a class="brand" href="/" aria-label="Spotify 3D, arquivo de escuta">
				<span class="brand-mark" aria-hidden="true"><i class="fa-solid fa-cassette-tape"></i></span>
				<span class="brand-copy">
					<strong>SPOTIFY 3D</strong>
					<small>arquivo de fitas · 001</small>
				</span>
			</a>
			<button class="back-button" id="back-button" type="button" aria-label="Voltar para a coleção">
				<span aria-hidden="true">←</span><span>coleção</span>
			</button>
			<div class="topbar-meta">
				<span class="status-dot"></span>
				<span>LOCAL MODE</span>
				<span class="topbar-divider"></span>
				<span id="clock">00:00:00</span>
			</div>
		</header>
		<nav class="side-rail" aria-label="Navegação da coleção">
			<span class="rail-marker is-active"></span>
			<span class="rail-marker"></span><span class="rail-marker"></span><span class="rail-marker"></span>
			<span class="rail-marker"></span><span class="rail-marker"></span><span class="rail-marker"></span>
			<span class="rail-divider"></span><span class="rail-symbol">?</span>
		</nav>

		<main class="workspace">
			<div class="rack-scroll" id="rack-scroll">
				<div class="stage" id="cassette-rack" aria-label="Coleção de fitas"></div>
			</div>

			<aside class="now-playing" aria-label="Reprodução atual">
				<!-- o iPod é construído no prompt 5 -->
			</aside>
		</main>
	</div>
</Layout>
```

Observações obrigatórias:

- O catálogo inteiro viaja para o cliente como JSON no atributo `data-catalog` do `#app`. O script lê `JSON.parse(root.dataset.catalog || '{"albums":[]}')`. Não use `define:vars` nem fetch.
- O trilho lateral tem **7** `.rail-marker` (o primeiro com `is-active`), depois `.rail-divider` e `.rail-symbol` com o caractere `?`. São puramente decorativos — não há JS ligado neles.
- A marca é um `<a href="/">`: no modo detalhe clicar nela recarrega a coleção.

#### 8. `src/pages/index.astro` — script da coleção

Dentro de `<script>` (módulo empacotado pelo Astro):

```js
import { createTapeShelf } from '../scripts/tape-shelf.js';

const root = document.querySelector('#app');
if (!root) throw new Error('Spotify 3D app root not found');

const catalog = JSON.parse(root.dataset.catalog || '{"albums":[]}');
const rack = document.querySelector('#cassette-rack');
const rackScroll = document.querySelector('#rack-scroll');
const albums = catalog.albums || [];
let albumIndex = 0;
let collectionScrollY = 0;

const shelf = rack && albums.length
    ? createTapeShelf({ container: rack, albums, onSelect: openAlbum })
    : null;
```

`openAlbum(index, { pushUrl = true, autoplay = true } = {})` recebe sua forma final no prompt 4; por ora ela deve, no mínimo: guardar `collectionScrollY = window.scrollY` quando ainda não estamos em modo detalhe, gravar `albumIndex = index`, adicionar `mode-detail` a `root` e chamar `shelf?.enter(index)`.

Liberação de recursos:

```js
// Libera a cena WebGL quando o documento está mesmo indo embora. Manter a cena
// viva para restaurações de bfcache preserva a última posição da estante quando
// o usuário volta com o botão do navegador.
window.addEventListener('pagehide', (event) => {
    if (!event.persisted) {
        shelf?.destroy();
    }
}, { once: true });
```

(nos prompts seguintes esse mesmo handler ganha `detailBackground?.destroy()`, `solarisPlayer?.destroy()` e `tapeCable?.destroy()`.)

**O scroll.** O palco 3D é `position: sticky` e ocupa a viewport inteira; quem cria altura de rolagem é o wrapper `.rack-scroll`, que ganha `height: calc(100svh + var(--rack-extra))` via CSS, com `--rack-extra` calculado em JS:

```js
function viewportHeight() {
    return document.documentElement.clientHeight || window.innerHeight;
}

function updateScroll() {
    if (!shelf || !rackScroll || root.classList.contains('mode-detail')) return;
    const total = Math.max(rackScroll.offsetHeight - viewportHeight(), 0);
    const progress = total > 0 ? window.scrollY / total : 0;
    shelf.setScroll(progress);
}

function syncRackScrollMetrics() {
    if (!rackScroll) return;
    // O percurso em CSS é proporcional à viewport, enquanto o percurso 3D é
    // proporcional à distância entre as fitas. Recalcule quando a viewport
    // mudar, em vez de manter um passo de 260px pensado só para desktop.
    const step = Math.round(Math.max(220, Math.min(300, viewportHeight() * 0.28)));
    const extra = Math.max(albums.length - 1, 0) * step;
    rackScroll.style.setProperty('--rack-extra', `${extra}px`);
    requestAnimationFrame(updateScroll);
}
```

Leia com atenção: o passo é **28% da altura da viewport, limitado ao intervalo [220px, 300px] e arredondado**, multiplicado por **(número de álbuns − 1)**. Com 8 álbuns e uma viewport de 900px: `0.28*900 = 252` → passo 252 → `--rack-extra: 1764px`. `updateScroll` converte `window.scrollY` em progresso 0..1 dividindo pela altura rolável real (`offsetHeight` do wrapper menos a viewport) e repassa para `shelf.setScroll`. O `requestAnimationFrame` no fim de `syncRackScrollMetrics` garante que o progresso seja recalculado só depois do layout aplicar a nova altura.

Trackpads e mouses horizontais:

```js
// Trackpads e mouses horizontais devem continuar navegando a estante vertical.
// Isso mantém a interação natural sem exigir um segundo layout horizontal, que
// tornaria a pilha de fitas mais difícil de ler.
function handleHorizontalWheel(event) {
    if (root.classList.contains('mode-detail')) return;
    const horizontalIntent = Math.abs(event.deltaX) > Math.abs(event.deltaY) || event.shiftKey;
    if (!horizontalIntent || !event.deltaX && !event.deltaY) return;
    event.preventDefault();
    window.scrollBy({ top: event.deltaX || event.deltaY, behavior: 'auto' });
}
```

Isto é: quando o gesto é predominantemente horizontal **ou** o shift está pressionado, o delta horizontal (ou o vertical, se o horizontal for zero) vira rolagem vertical da página. O listener precisa ser registrado com `{ passive: false }` porque chama `preventDefault()`.

Registro dos listeners e inicialização:

```js
window.addEventListener('scroll', updateScroll, { passive: true });
window.addEventListener('wheel', handleHorizontalWheel, { passive: false });
window.addEventListener('resize', syncRackScrollMetrics, { passive: true });
if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
syncRackScrollMetrics();
if (!new URLSearchParams(location.search).has('fita')) {
    window.scrollTo(0, 0);
}
updateScroll();
```

O relógio da topbar:

```js
function updateClock() {
    const clock = document.querySelector('#clock');
    if (clock) clock.textContent = new Date().toLocaleTimeString('pt-BR', { hour12: false });
}

setInterval(updateClock, 1000);
updateClock();
```

Formato pt-BR 24h (`HH:MM:SS`), atualizado a cada segundo, com uma chamada imediata para não deixar `00:00:00` no ar.

#### 9. CSS da tela de coleção

Acrescente ao bloco `<style is:global>` de `src/pages/index.astro`, depois das regras base do prompt 1. Valores literais:

```css
.workspace, .topbar { position: relative; z-index: 2; }

.topbar { display: flex; align-items: center; justify-content: space-between; height: 88px; padding: 0 clamp(24px, 4.7vw, 78px); border-bottom: 1px solid rgba(255, 236, 204, .13); }
#app:not(.mode-detail) .topbar { border-bottom-color: transparent; background: linear-gradient(180deg, rgba(20, 15, 14, .38), transparent); position: absolute; top: 0; right: 0; left: 0; z-index: 5; }
#app:not(.mode-detail) .brand, #app:not(.mode-detail) .topbar-meta { opacity: 1; pointer-events: auto; }
#app:not(.mode-detail) .bottom-note { display: none; }
.brand { display: flex; align-items: center; gap: 12px; color: #f2eadc; text-decoration: none; }
.brand-mark { display: grid; place-items: center; width: 42px; height: 42px; border: 1px solid rgba(235, 198, 145, .65); border-radius: 50%; color: #221916; background: #dca262; box-shadow: 0 0 0 4px rgba(220, 162, 98, .1), inset 0 0 0 2px rgba(255, 241, 212, .2); font-size: 18px; transform: rotate(-5deg); transition: transform .25s ease, box-shadow .25s ease; }
.brand:hover .brand-mark { box-shadow: 0 0 0 7px rgba(220, 162, 98, .13), inset 0 0 0 2px rgba(255, 241, 212, .25); transform: rotate(4deg) scale(1.04); }
.brand-copy strong, .brand-copy small { display: block; }
.brand-copy strong { color: #f3e7d1; font: 700 23px/.78 "Fraunces", Georgia, serif; letter-spacing: .035em; }
.brand-copy small { margin-top: 8px; color: #d8ccba; font: 8px/1 "JetBrains Mono", monospace; letter-spacing: .18em; text-transform: uppercase; }
.topbar-meta { display: flex; align-items: center; gap: 10px; color: #dbd5cc; font: 9px "JetBrains Mono", monospace; letter-spacing: .17em; text-shadow: 0 1px 3px #000; }
.status-dot, .live-dot { width: 6px; height: 6px; border-radius: 50%; background: #c7ec7b; box-shadow: 0 0 12px #a8c66c; }
.topbar-divider { width: 1px; height: 17px; margin: 0 8px; background: rgba(255,255,255,.35); }

.side-rail { position: fixed; z-index: 6; top: 50%; left: 34px; display: flex; flex-direction: column; gap: 10px; align-items: center; transform: translateY(-50%); }
.rail-marker { display: block; width: 16px; height: 2px; background: #6d6660; opacity: .7; }
.rail-marker.is-active { width: 17px; background: #f1eadf; opacity: 1; }
.rail-divider { width: 1px; height: 17px; margin-top: 4px; background: #4e4945; }
.rail-symbol { margin-top: 245px; color: #d4cbc0; font: 20px Georgia, serif; }
.mode-detail .side-rail { opacity: 0; pointer-events: none; }

.workspace { max-width: 1510px; margin: 0 auto; }
#app:not(.mode-detail) .workspace { max-width: none; padding: 0; }
#app:not(.mode-detail) .now-playing { display: none; }

.rack-scroll { position: relative; }
#app:not(.mode-detail) .rack-scroll { height: calc(100svh + var(--rack-extra, 0px)); }

.stage { position: relative; width: 100%; }
#app:not(.mode-detail) .stage { position: sticky; top: 0; height: 100svh; }
```

E, no bloco de media query de 720px (declarado uma única vez no fim da folha; o prompt 4 e o prompt 5 acrescentam regras a este mesmo bloco):

```css
@media (max-width: 720px) {
	.topbar { height: 72px; padding: 0 20px; }
	.topbar-meta span:not(.status-dot):not(:last-child) { display: none; }
}
```

Notas sobre o CSS:

- **Modo coleção:** a topbar sai do fluxo (`position: absolute; top:0; right:0; left:0; z-index: 5`), perde a borda inferior e ganha um gradiente `rgba(20,15,14,.38) → transparent` — ela **flutua** sobre o canvas de fitas, que ocupa a viewport inteira. No modo detalhe (prompt 4) ela volta a ser `relative`.
- `--rack-extra` tem fallback `0px` no `calc()` para o layout não quebrar no primeiro frame, antes de o JS rodar.
- `.stage` sticky com `top: 0; height: 100svh` é o que segura o canvas fixo enquanto `.rack-scroll` rola: essa dupla (wrapper alto + palco grudado) é o mecanismo inteiro do scroll-driven 3D. Use `svh`, não `vh`, para não brigar com a barra de endereço em mobile.
- O trilho lateral usa `position: fixed` a 34px da esquerda, centralizado verticalmente por `top: 50%` + `translateY(-50%)`. O `?` tem `margin-top: 245px` — é um deslocamento intencional que o joga para bem abaixo dos marcadores.
- `.status-dot` e `.live-dot` compartilham a mesma regra: bolinha verde `#c7ec7b` de 6px com halo `0 0 12px #a8c66c`. `.live-dot` só é usada na rota `/2` (prompt 9), mas a regra mora aqui.
- A regra `#app:not(.mode-detail) .bottom-note { display: none; }` é mantida por compatibilidade mesmo sem elemento correspondente no HTML atual; não a remova.
- Em telas ≤720px a topbar encolhe para 72px e o meta esconde tudo que não seja o ponto de status e o último filho — ou seja, sobram só a bolinha verde e o relógio; o texto "LOCAL MODE" e o divisor somem.

Ao final, `npm run dev`: abrindo `/` você deve ver o fundo `#201819`, a topbar flutuando, o trilho à esquerda, a pilha de 8 fitas vista de cima em leve inclinação, o cursor virando `pointer` sobre uma fita, a fita inclinando e avançando no hover, e a rolagem da página deslizando a câmera do topo ao fim da pilha. Clicar numa fita entra em modo detalhe (que o prompt 4 vai completar).

---
`````

Materiais · Aula 3

# Modo Detalhe, Player iPod & Fio Verlet

Modo de inspeção 360° da fita cassete, navegação na playlist de músicas, construção do player skeumórfico estilo iPod e física de cabo flexível em SVG conectando WebGL ao DOM.Modo Detalhe

## Prompt 4 — Tela de Detalhe da Fita e Playlist

Transição cinemática de câmera para o modo detalhe: inspeção 360° da fita por arrasto do mouse e lista completa de músicas com seleção e status de reprodução.

1. 

  Prompt de código

#### Tela de Detalhe da Fita e Playlist

  Transição suave entre modos list e detail, rotação livre da fita com amortecimento de inércia e renderização dinâmica da tracklist.

  

  

  Prompt de Código

  

`````
# Prompt 4 — Tela de detalhe da fita: playlist, foco e roteamento

Continuando o projeto **Spotify 3D**. Já existem: a fundação (prompt 1), a fita 3D em `src/scripts/tape-shelf.js` (prompt 2) e a tela de coleção com pilha vertical, scroll sticky, hover por raycast, topbar e trilho lateral (prompt 3). O `createTapeShelf` já tem `mode` (`'list'` | `'detail'`), `focusIndex`, os objetos `CAMERA.list`/`CAMERA.detail`, o loop com os fatores de lerp e os métodos `enter/exit/setScroll/setPlayback/getFocusedCableAnchor/destroy`.

Agora você vai construir a **segunda tela**: o detalhe da fita — uma única fita deitada de frente para a câmera, girável com o mouse, ao lado da playlist. Escreva tudo em português do Brasil.

---

#### 1. `mode-detail`: a chave de tudo

A tela inteira é alternada por **uma classe** no `#app`: `mode-detail`. Não há segunda página, nem componente montado/desmontado — todo seletor relevante é prefixado por `#app.mode-detail` ou `#app:not(.mode-detail)`, e a mesma marcação serve às duas telas. Isso é o que permite a transição contínua da fita 3D entre coleção e detalhe: o `<canvas>` do Three nunca é recriado.

#### 2. Câmera e alvos 3D do modo detalhe

Em `src/scripts/tape-shelf.js`, o alvo de câmera do modo detalhe já está declarado:

```js
const CAMERA = {
    list: isShelfLayout ? { position: [0, 0, 10.4], fov: 32 } : { position: [0, 0, 9.6], fov: 32 },
    detail: { position: [0, 0.05, 10.8], fov: 36 },
};
```

Ao entrar no detalhe: a câmera vai para **[0, 0.05, 10.8]** com **fov 36** (mais aberta e mais recuada que a lista) e o **pitch volta a 0** (`targetPitch = mode === 'list' && !isShelfLayout ? LIST_PITCH : 0`), ou seja, o olhar deixa de ser de cima e fica frontal. Todos os lerps são os já definidos: posição X/Z e fov a 0.1, posição Y e pitch a 0.12.

No laço por `group`, complete o bloco de modo detalhe **exatamente** assim:

```js
if (mode === 'detail') {
    if (isFocused) {
        targetRotY = dragRotation.y;
        targetRotX = Math.PI / 2 + dragRotation.x;
        targetRotZ = 0;
        targetZ = 0.9;
        targetY = 0;
        targetX = 0;
        targetScale = 1.12;
        targetOpacity = 1;
    } else {
        targetRotX = 0;
        targetZ = -2.2;
        targetY = group.userData.baseY + (index < focusIndex ? 3.4 : -3.4);
        targetX = group.userData.baseX || 0;
        targetScale = 0.82;
        targetOpacity = 0;
    }
}
```

Leitura do que isso produz:

- **A fita focada** gira para `rotation.x = π/2`. Como no modo lista a fita está "em pé" mostrando a lombada, girar 90° em X **deita a face impressa (a face +y, a de cima) para a câmera** — é assim que a arte do álbum passa a ocupar a tela. Ela também vai para o centro absoluto (`x = 0`, `y = 0`), avança para `z = 0.9` e cresce para escala **1.12**. `rotation.z` volta a 0 (relevante quando se veio da rota `/2`, onde as fitas estão de lombada em π/2).
- **As não-focadas** são varridas para fora: opacidade **0**, escala **0.82**, `z = -2.2` (recuam para trás do plano da focada) e saltam **±3.4** em Y a partir da sua posição base — `+3.4` (para cima) se o índice for **menor** que o focado, `−3.4` (para baixo) se for **maior**. Isso preserva a metáfora da pilha: quem estava acima sai por cima, quem estava abaixo sai por baixo, e ao voltar para a coleção elas retornam pelo mesmo caminho.

A opacidade é aplicada percorrendo `group.userData.materials` e escrevendo `mat.opacity`. Todos os materiais do casco precisam ter sido criados com `transparent: true` para isso funcionar.

#### 3. Peças internas visíveis só no foco (`detailParts`)

Ao construir cada fita, os componentes internos foram agrupados e escondidos:

```js
group.userData.detailParts = [windowMesh, tapeStrip, glassMesh, cableSocket, cablePlug, ...cavities, ...apertures, ...reelHolders, ...reels];
group.userData.detailParts.forEach((part) => { part.visible = false; });
```

E no início de cada iteração do loop de animação:

```js
const isFocused = mode === 'detail' && index === focusIndex;
group.userData.detailParts.forEach((part) => { part.visible = isFocused; });
```

Isto é: **a janela recuada, a fita magnética, o vidro translúcido, o soquete e o plugue do fone, as cavidades, os aros das aberturas, os suportes e os carretéis só existem visualmente na fita focada.** Na coleção elas ficam ocultas — o que economiza dezenas de draw calls por frame com 8 fitas e, mais importante, mantém a pilha lendo como lombadas limpas em vez de um amontoado de detalhes minúsculos. A revelação do mecanismo interno é justamente o prêmio de abrir a fita.

#### 4. Arrastar para girar

Estado no módulo:

```js
let isDragging = false;
let dragPointerId = null;
let dragStart = { x: 0, y: 0 };
let dragRotation = { x: 0, y: 0 };
```

Handlers, literais:

```js
function handleMove(event) {
    if (mode === 'detail') {
        if (isDragging) {
            const dx = event.clientX - dragStart.x;
            const dy = event.clientY - dragStart.y;
            dragRotation.y = Math.max(-0.85, Math.min(0.85, dx * 0.008));
            dragRotation.x = Math.max(-0.7, Math.min(0.7, -dy * 0.008));
            return;
        }
        const index = pick(event);
        renderer.domElement.style.cursor = index === focusIndex ? 'grab' : 'default';
        return;
    }
    const index = pick(event);
    hoveredIndex = index;
    renderer.domElement.style.cursor = index >= 0 ? 'pointer' : 'default';
}

function handleLeave() {
    if (isDragging) return;
    hoveredIndex = -1;
    renderer.domElement.style.cursor = 'default';
}

function handlePointerDown(event) {
    if (mode !== 'detail' || focusIndex < 0 || pick(event) !== focusIndex) return;
    isDragging = true;
    dragPointerId = event.pointerId;
    dragStart = { x: event.clientX, y: event.clientY };
    dragRotation = { x: 0, y: 0 };
    renderer.domElement.setPointerCapture?.(event.pointerId);
    renderer.domElement.style.cursor = 'grabbing';
    event.preventDefault();
}

function handlePointerUp(event) {
    if (!isDragging || (dragPointerId !== null && event.pointerId !== dragPointerId)) return;
    isDragging = false;
    dragPointerId = null;
    renderer.domElement.releasePointerCapture?.(event.pointerId);
    renderer.domElement.style.cursor = mode === 'detail' ? 'grab' : 'default';
}

function handleClick(event) {
    if (mode !== 'list') return;
    const index = pick(event);
    if (index >= 0) onSelect?.(index);
}
```

Regras que não podem mudar:

- O arraste **só começa se o raycast acertar exatamente a fita focada** (`pick(event) !== focusIndex` aborta). Arrastar o vazio ao redor não gira nada.
- **Sensibilidade `0.008` rad por pixel** nos dois eixos. **Limites: Y em ±0.85 rad** (≈ ±48,7°) e **X em ±0.7 rad** (≈ ±40,1°). O eixo X é invertido (`-dy`) para que puxar o mouse para baixo incline a fita mostrando a borda de cima — o gesto natural de "tombar" um objeto.
- `dragRotation` é **absoluto em relação ao ponto onde o arraste começou** (`dragStart`), não acumulativo: cada `pointerdown` zera `dragRotation`, então a fita sempre volta ao ângulo neutro no início de um novo gesto e o deslocamento total do cursor mapeia diretamente no ângulo.
- `setPointerCapture` (com `?.`) mantém os eventos chegando mesmo quando o cursor sai do canvas; `pointercancel` usa o mesmo handler de `pointerup`.
- `handleLeave` retorna cedo se estiver arrastando, para não zerar o hover no meio do gesto.
- `handleClick` só age em modo lista — um arraste terminando sobre a fita focada nunca dispara `onSelect`.
- Cursores: `grab` sobre a fita focada, `grabbing` durante o arraste, `default` fora dela.

Nos métodos expostos:

```js
enter(index) {
    mode = 'detail';
    focusIndex = index;
    hoveredIndex = -1;
    isDragging = false;
    dragPointerId = null;
    dragRotation = { x: 0, y: 0 };
    renderer.domElement.style.cursor = 'grab';
},
exit() {
    mode = 'list';
    focusIndex = -1;
},
```

Repare que `exit()` **não** zera `dragRotation`: a fita simplesmente volta ao alvo do modo lista pelos lerps, e o próximo `enter()` limpa o estado.

Complemente com o selo CSS `ARRASTE PARA GIRAR` (regra `#app.mode-detail .stage::after`, abaixo) — é a única affordance do gesto, então ela é obrigatória.

#### 5. O script da página: abrir e fechar um álbum

Em `src/pages/index.astro`, substitua a versão provisória de `openAlbum` pela definitiva e adicione `closeAlbum`. Os módulos `detailBackground`, `solarisPlayer`, `tapeCable` e `syncCoverPalette` são criados nos prompts 6, 7 e 8 — aqui você já faz as chamadas com optional chaining, e elas viram no-op enquanto os módulos não existirem.

```js
function openAlbum(index, { pushUrl = true, autoplay = true } = {}) {
    if (!root.classList.contains('mode-detail')) {
        collectionScrollY = window.scrollY;
    }
    albumIndex = index;
    trackIndex = 0;
    isPlaying = false;
    audio.pause();
    solarisPlayer?.setPlaying(false);
    audio.currentTime = 0;
    root.classList.add('mode-detail');
    detailBackground?.setActive(true);
    solarisPlayer?.setActive(true);
    tapeCable?.setActive(true);
    root.style.setProperty('--tint', currentAlbum()?.color || '#886644');
    syncCoverPalette(currentAlbum());
    shelf?.enter(index);
    loadTrack(autoplay);
    if (pushUrl) {
        const id = currentAlbum()?.id;
        if (id) history.pushState({ album: id }, '', `?fita=${id}`);
    }
}

function closeAlbum({ pushUrl = true } = {}) {
    detailBackground?.setActive(false);
    solarisPlayer?.setActive(false);
    tapeCable?.setActive(false);
    root.classList.remove('mode-detail');
    shelf?.exit();
    // O modo detalhe é mais curto que a coleção. Restaure a posição capturada
    // depois que a altura da estante voltar, senão o navegador prende o scrollY
    // em zero enquanto a visão de detalhe está aberta.
    requestAnimationFrame(() => {
        window.scrollTo({ top: collectionScrollY, left: 0, behavior: 'auto' });
        requestAnimationFrame(updateScroll);
    });
    if (pushUrl) history.pushState({}, '', location.pathname);
}
```

**Contrato explícito com os outros módulos** — não omita nenhuma destas chamadas, na ordem dada:

- `openAlbum` → `detailBackground.setActive(true)`, `solarisPlayer.setActive(true)`, `tapeCable.setActive(true)`, `root.style.setProperty('--tint', album.color)` e `syncCoverPalette(album)` (que, de forma assíncrona, extrai a paleta da capa e depois reescreve `--tint` com `palette.accent`, além de alimentar `detailBackground.setPalette` e `solarisPlayer.setPalette`).
- `closeAlbum` → os mesmos três `setActive(false)`.
- `openAlbum` também para o áudio e zera `currentTime` antes de trocar de álbum, e sempre chama `shelf.enter(index)` **antes** de `loadTrack`.
- O player (prompt 5) chama `shelf?.setPlayback(albumIndex, isPlaying)` a cada atualização, o que faz os carretéis da fita focada girarem enquanto toca.

#### 6. Roteamento por query string

```js
if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
```

(já introduzido no prompt 3 — mantenha).

Botão voltar e histórico:

```js
backButton?.addEventListener('click', () => closeAlbum());

window.addEventListener('popstate', () => {
    const requested = new URLSearchParams(location.search).get('fita');
    const index = requested ? albums.findIndex((album) => album.id === requested) : -1;
    if (index >= 0) openAlbum(index, { pushUrl: false, autoplay: false });
    else closeAlbum({ pushUrl: false });
});

const initialId = new URLSearchParams(location.search).get('fita');
const initialIndex = initialId ? albums.findIndex((album) => album.id === initialId) : -1;
if (initialIndex >= 0) openAlbum(initialIndex, { pushUrl: false, autoplay: false });
```

Regras:

- A URL de um álbum aberto é **`?fita=<id>`**, com `history.pushState({ album: id }, '', ...)`. Fechar volta para `location.pathname` puro com `history.pushState({}, '', ...)`.
- Ao **abrir direto por URL** (F5 numa página `?fita=...`, ou vindo da rota `/2`), chame `openAlbum` com `{ pushUrl: false, autoplay: false }`. **Sem autoplay** — é uma exigência dos navegadores (áudio sem gesto do usuário é bloqueado) e evita som inesperado ao colar um link; o `pushUrl: false` impede duplicar a entrada no histórico que já está lá.
- No `popstate`, a mesma lógica: id presente → abre sem push e sem autoplay; id ausente → fecha sem push. Assim, os botões voltar/avançar do navegador atravessam as duas telas naturalmente.
- No prompt 3 já existe, logo depois de `syncRackScrollMetrics()`, o guard `if (!new URLSearchParams(location.search).has('fita')) { window.scrollTo(0, 0); }` — ele zera o scroll na entrada normal, mas **não** quando a página abre já num álbum (aí a posição não importa e mexer nela atrapalharia a restauração).

**Por que `scrollRestoration = 'manual'` e por que dois `requestAnimationFrame` no `closeAlbum`.** No modo detalhe, `.rack-scroll` passa a ter `height: auto` — a página encolhe para pouco mais que uma viewport e o navegador **clampa `window.scrollY` para perto de zero**. Se deixássemos a restauração automática do navegador agir, ou se tentássemos `window.scrollTo` no mesmo frame em que a classe `mode-detail` é removida, o valor seria descartado, porque a altura antiga (`calc(100svh + var(--rack-extra))`) ainda não voltou ao DOM. Por isso: (1) `history.scrollRestoration = 'manual'` desliga a heurística do navegador; (2) `collectionScrollY` é capturado no início de `openAlbum`, **só quando ainda não estamos em detalhe** (para não sobrescrever com um valor já clampado ao trocar de álbum estando em detalhe); (3) o `closeAlbum` remove a classe e agenda o `scrollTo` para o **próximo frame**, quando o layout já recalculou a altura da estante; (4) um **segundo** `requestAnimationFrame` chama `updateScroll`, para que a estante 3D só leia o `scrollY` depois que ele foi de fato aplicado — sem esse segundo frame o progresso seria calculado com o `scrollY` anterior e a câmera daria um salto visível.

#### 7. CSS do modo detalhe

Acrescente ao `<style is:global>` de `src/pages/index.astro`. Valores literais:

```css
#app.mode-detail { background: transparent; }
#app.mode-detail::after { position: fixed; z-index: 1; inset: 0; background: radial-gradient(ellipse 58% 70% at 50% 53%, transparent 38%, rgba(5,6,8,.035) 66%, rgba(4,5,7,.16) 100%); content: ''; pointer-events: none; }

#app.mode-detail .topbar { border-bottom-color: rgba(255,255,255,.17); background: linear-gradient(180deg, rgba(5,6,8,.76), rgba(5,6,8,.25)); box-shadow: 0 8px 28px rgba(0,0,0,.25); backdrop-filter: blur(12px); }

.back-button { display: none; align-items: center; gap: 9px; padding: 9px 16px 9px 12px; border: 1px solid rgba(245,232,210,.58); border-radius: 999px; color: #fff6e7; background: rgba(5,6,8,.52); box-shadow: 0 4px 12px rgba(0,0,0,.28); font: 10px monospace; letter-spacing: .12em; text-transform: uppercase; cursor: pointer; transition: border-color .2s, color .2s; }
.back-button span:first-child { font-size: 13px; }
.back-button:hover { border-color: #e0a05b; color: #e5a05b; }
#app.mode-detail .back-button { display: inline-flex; }

#app.mode-detail .workspace { display: grid; grid-template-columns: 1.15fr .85fr; gap: clamp(30px, 4.4vw, 72px); align-items: center; min-height: calc(100svh - 162px); padding: clamp(30px, 6vh, 64px) clamp(24px, 4.7vw, 78px); }
#app.mode-detail .rack-scroll { height: auto; }

#app.mode-detail .stage::before { position: absolute; top: 50%; left: 50%; z-index: 0; width: 82%; height: 61%; border-radius: 50%; background: radial-gradient(ellipse at center, rgba(0,0,0,.18) 0%, rgba(0,0,0,.1) 39%, color-mix(in srgb, var(--tint) 36%, transparent) 57%, transparent 76%); content: ''; filter: blur(52px); opacity: .58; pointer-events: none; transform: translate(-50%, -50%); }
#app.mode-detail .stage::after { position: absolute; right: 5%; bottom: 8%; z-index: 3; padding: 7px 10px; border: 1px solid rgba(255,255,255,.18); border-radius: 999px; color: #f0e8da; background: rgba(4,5,7,.6); box-shadow: 0 4px 13px rgba(0,0,0,.35); content: 'ARRASTE PARA GIRAR'; font: 9px monospace; letter-spacing: .16em; }
#app.mode-detail .stage canvas { position: relative; z-index: 1; touch-action: none; filter: drop-shadow(0 30px 30px rgba(0, 0, 0, .72)) drop-shadow(0 0 20px rgba(0,0,0,.38)); }
#app.mode-detail .stage { height: clamp(440px, 70vh, 720px); overflow: visible; }
```

E acrescente aos blocos de media query já existentes (declare o de 900px; complete o de 720px criado no prompt 3):

```css
@media (max-width: 900px) {
	#app.mode-detail .workspace { display: block; }
	#app.mode-detail .stage { height: 380px; margin-bottom: 28px; }
}
@media (max-width: 720px) {
	/* ...regras da topbar do prompt 3... */
	#app.mode-detail .workspace { padding: 30px 20px 40px; }
}
```

Notas obrigatórias sobre este CSS:

- **`#app.mode-detail { background: transparent; }`** é o que revela o canvas de fundo WebGL (prompt 7), que fica em `position: fixed; inset: 0; z-index: 0`. A transição de 1.1s declarada no `#app` base cuida do dissolve.
- **A vinheta `::after` do `#app`** é `fixed`, `z-index: 1`, e escurece só as bordas: transparente até 38% do raio, `rgba(5,6,8,.035)` em 66% e `rgba(4,5,7,.16)` na borda. É deliberadamente sutil — ela existe para dar profundidade ao fundo animado sem sujar o centro. `pointer-events: none` é obrigatório: sem ele, nenhum clique chegaria ao canvas.
- **O glow elíptico atrás da fita** é `#app.mode-detail .stage::before`: uma elipse centrada (`top/left: 50%` + `translate(-50%,-50%)`) de **82% × 61%** do palco, `border-radius: 50%`, com um `radial-gradient` que vai de preto translúcido no miolo (`rgba(0,0,0,.18)` a 0%, `rgba(0,0,0,.1)` a 39%) para **`color-mix(in srgb, var(--tint) 36%, transparent)` a 57%** e transparente a 76%, tudo com `filter: blur(52px)` e `opacity: .58`. É este `color-mix` que faz o halo atrás da fita assumir a cor do álbum atual, seguindo a `--tint` que `syncCoverPalette` reescreve. Fica em `z-index: 0`, atrás do canvas.
- **O canvas em modo detalhe** ganha `z-index: 1`, `touch-action: none` (indispensável para o arraste em telas de toque não virar rolagem da página) e um `drop-shadow` duplo: `0 30px 30px rgba(0,0,0,.72)` (a sombra projetada da fita, que segue a silhueta real por ser filtro no canvas com alpha) mais `0 0 20px rgba(0,0,0,.38)` (o contato/ambiente). `drop-shadow`, não `box-shadow` — o canvas é transparente e o box-shadow desenharia um retângulo.
- O **selo "ARRASTE PARA GIRAR"** fica no canto inferior direito do palco (`right: 5%; bottom: 8%`), `z-index: 3` (acima do canvas), pílula com `border-radius: 999px`, texto via `content`, `font: 9px monospace`, `letter-spacing: .16em`.
- O palco no detalhe tem altura `clamp(440px, 70vh, 720px)` e `overflow: visible` (para a sombra e o glow escaparem), e o `.rack-scroll` volta a `height: auto` — é isso que faz a página encolher e exige o cuidado de scroll descrito acima.
- O **grid do workspace** é `1.15fr .85fr`: a fita (esquerda) recebe pouco mais de espaço que o iPod (direita), com `gap: clamp(30px, 4.4vw, 72px)`, `align-items: center`, `min-height: calc(100svh - 162px)` (viewport menos a topbar de 88px e uma folga de 74px) e `padding: clamp(30px, 6vh, 64px) clamp(24px, 4.7vw, 78px)`. O `max-width: 1510px; margin: 0 auto` do `.workspace` base continua valendo aqui (e só aqui — na coleção ele é anulado por `max-width: none`).
- A **topbar no detalhe** volta ao fluxo (`position: relative; z-index: 2` da regra base), ganha borda inferior `rgba(255,255,255,.17)`, gradiente escuro `rgba(5,6,8,.76) → rgba(5,6,8,.25)`, sombra `0 8px 28px rgba(0,0,0,.25)` e `backdrop-filter: blur(12px)` — ela vira uma faixa de vidro fosco sobre o fundo animado.
- O **botão voltar** só aparece em detalhe (`display: none` no base, `display: inline-flex` sob `#app.mode-detail`). Contém uma seta `←` (com `font-size: 13px` no primeiro `<span>`) e a palavra "coleção"; no hover a borda e o texto viram `#e0a05b`/`#e5a05b`.
- **Breakpoint 900px:** o grid vira `display: block` — a fita passa a ficar acima do iPod, empilhados, com o palco fixado em `height: 380px` e `margin-bottom: 28px`.
- **Breakpoint 720px:** o padding do workspace cai para `30px 20px 40px` (além das regras de topbar do prompt 3 e das do iPod, prompt 5).
- O trilho lateral some no detalhe pela regra `.mode-detail .side-rail { opacity: 0; pointer-events: none; }` já escrita no prompt 3.

Ao final: clicar numa fita da coleção deve deitar aquela fita de frente para você em escala 1.12, dissolver as outras, revelar o mecanismo interno, mudar a URL para `?fita=<id>`, acender o halo com a cor do álbum; arrastar deve girá-la dentro dos limites; o botão voltar (e o botão voltar do navegador) deve devolver a pilha **na mesma posição de scroll** de onde você saiu.

---
`````

Player iPod

## Prompt 5 — O Player iPod Skeumórfico

Construção do player retrô: carcaça metálica com textura escovada, display LCD monocromático, click-wheel tátil e motor completo de áudio HTML5 com shuffle e repeat.

1. 

  Prompt de componente

#### Player iPod: Carcaça, Tela e Reprodução

  Markup semântico aside.now-playing, estilização detalhada de botões e tela, e lógica completa de reprodução com sincronia de faixas.

  

  

  Prompt de Código

  

`````
# Prompt 5 — O player iPod: carcaça skeumórfica, tela e motor de reprodução

Você está construindo o projeto "Spotify 3D", um site Astro que exibe uma estante 3D de fitas cassete (Three.js) e, ao abrir uma fita, mostra um player no estilo iPod clássico ao lado dela. Os prompts 1 a 4 já foram executados: a fundação do projeto Astro (layout, fontes, estilos globais), a fita cassete 3D, a tela de coleção e a tela de detalhe já existem e funcionam. Sua tarefa agora é construir **o player iPod**: o markup `<aside class="now-playing">`, todo o CSS dele e toda a lógica de reprodução de áudio. Nada mais.

## Contexto que você pode assumir como já existente

**Arquivo alvo:** `src/pages/index.astro`. Ele é um componente Astro com três partes: o frontmatter (entre `---`), o markup, um bloco `<script>` (módulo, com imports ESM) e um bloco `<style is:global>`. Você vai **adicionar** conteúdo às quatro partes; não reescreva o que já existe.

**O layout `src/layouts/Layout.astro` já carrega**, no `<head>`:
- Google Fonts: `Fraunces` (pesos 400, 600, 700 e itálico 500) e `JetBrains Mono` (400, 500, 700).
- Font Awesome 6.7.2 via `https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.7.2/css/all.min.css`.

**O frontmatter de `src/pages/index.astro` já contém:**

```astro
---
import Layout from '../layouts/Layout.astro';
import library from '../data/albums.json';

const firstAlbum = library.albums[0];
const firstTrack = firstAlbum?.tracks[0];
---
```

**O formato de `src/data/albums.json`** (usado para renderizar o player) é:

```json
{
  "name": "Arquivo de escuta",
  "version": 2,
  "albums": [
    {
      "id": "guns-n-roses-appetite",
      "title": "Appetite for Destruction",
      "shortTitle": "Appetite",
      "artist": "Guns N' Roses",
      "year": 1987,
      "color": "#171419",
      "accent": "#ed2447",
      "ink": "#f7d879",
      "cover": "/covers/guns-n-roses-appetite.jpg",
      "tracks": [
        { "title": "Paradise City", "src": "/audio/guns-n-roses/01-paradise-city.mp3", "duration": "6:46" },
        { "title": "Welcome to the Jungle", "src": "/audio/guns-n-roses/02-welcome-to-the-jungle.mp3", "duration": "4:33" }
      ]
    }
  ]
}
```

**Módulos já existentes que o player consome (não os crie, apenas use):**
- `../scripts/tape-shelf.js` exporta `createTapeShelf({ container, albums, onSelect })`, cujo objeto retornado tem, entre outros, o método `setPlayback(index, playing)`.
- `../scripts/solaris-player.js` exporta a classe `SolarisPlayer`, instanciada com um `<canvas>`; tem os métodos `attachAudio(audioElement)`, `prepareAudio()` (pode devolver uma Promise — é o destravamento do AudioContext), `setPlaying(boolean)`, `setActive(boolean)`, `setPalette(palette)` e `destroy()`. A esfera reativa desenhada dentro do canvas é assunto de outro prompt: aqui você apenas reserva o espaço e cria o `<canvas id="solaris-player-canvas">`.
- O bloco `<script>` já declara as variáveis de estado da aplicação: `root` (o `#app`), `catalog`, `albums`, `albumIndex`, `trackIndex`, `isPlaying`, `shuffleEnabled`, `repeatEnabled`, `shelf`, `solarisPlayer` e os helpers `currentAlbum()` / `currentTrack()`. Se algum deles não existir ainda no arquivo, declare-o exatamente como especificado abaixo.

**Contexto de layout já existente (não altere, só saiba que existe):** o `<main class="workspace">` em modo detalhe é `display: grid; grid-template-columns: 1.15fr .85fr;` com `align-items: center`. O player ocupa a segunda coluna. Existe a regra `#app:not(.mode-detail) .now-playing { display: none; }` — o player só aparece na tela de detalhe.

---

## 1. Markup: o `<aside class="now-playing">`

Insira o bloco abaixo dentro do `<main class="workspace">`, **depois** do `<div class="rack-scroll">`. Reproduza a estrutura exatamente, incluindo a ordem dos elementos e os `id`s (o CSS e o JS dependem deles literalmente).

```astro
<aside class="now-playing" aria-label="Reprodução atual">
	<div class="player-shell">
		<span class="player-jack" id="player-jack" aria-hidden="true"><span class="player-jack-sleeve"></span><span class="player-jack-metal"></span></span><span class="player-jack-port" aria-hidden="true"></span>
		<div class="ipod-screen">
		<div class="player-topline">
			<span>LOCAL DECK <b>01</b></span>
			<span class="player-state"><i></i><strong id="player-state">PAUSADO</strong></span>
		</div>
		<div class="solaris-player">
			<canvas id="solaris-player-canvas" aria-label="Esfera Solaris reativa à música"></canvas>
		</div>
		<div class="player-identity">
			<figure class="player-cover">
				<img id="player-cover" src={firstAlbum?.cover} alt={firstAlbum?.title ?? 'Capa do álbum'} />
			</figure>
			<div class="player-heading">
				<span class="player-kicker" id="track-kicker">{firstAlbum?.artist ?? ''}</span>
				<h2 id="album-name">{firstAlbum?.title ?? ''}</h2>
				<p><span id="album-year">{firstAlbum?.year ?? ''}</span><span>FITA ORIGINAL · SIDE A</span></p>
			</div>
		</div>
		<div class="now-playing-track">
			<div><span class="np-label">TOCANDO AGORA</span><span class="np-index">FAIXA <b id="track-number">01</b></span></div>
			<strong id="track-name">{firstTrack?.title ?? ''}</strong>
		</div>
		<div class="track-list-head"><span>FAIXAS DA FITA</span><span id="track-count">00 FAIXAS</span></div>
		<div class="track-list" id="track-list"></div>
		<div class="progress-row"><span id="current-time">0:00</span><input id="progress-control" class="progress" type="range" min="0" max="100" value="0" step="0.1" aria-label="Progresso da faixa" /><span id="total-time">{firstTrack?.duration ?? '0:00'}</span></div>
		</div>
		<div class="player-controls">
			<button class="icon-button" id="shuffle-button" type="button" aria-label="Embaralhar playlist" title="Embaralhar playlist"><i class="fa-solid fa-shuffle" aria-hidden="true"></i></button>
			<button class="icon-button" id="previous-button" type="button" aria-label="Faixa anterior" title="Faixa anterior"><i class="fa-solid fa-backward-step" aria-hidden="true"></i></button>
			<button class="play-button" id="play-button" type="button" aria-label="Reproduzir" title="Reproduzir"><i class="fa-solid fa-play" aria-hidden="true"></i></button>
			<button class="icon-button" id="next-button" type="button" aria-label="Próxima faixa" title="Próxima faixa"><i class="fa-solid fa-forward-step" aria-hidden="true"></i></button>
			<button class="icon-button" id="repeat-button" type="button" aria-label="Repetir faixa" title="Repetir faixa"><i class="fa-solid fa-repeat" aria-hidden="true"></i></button>
		</div>
	</div>
</aside>
```

Detalhes que **não** podem mudar:
- O `<span class="player-jack">` e o `<span class="player-jack-port">` são irmãos **coladinhos, sem espaço em branco entre eles no HTML**, e ambos ficam antes da `.ipod-screen`, como filhos diretos de `.player-shell`.
- A `.ipod-screen` engloba **tudo**: topline, solaris, identidade, faixa atual, cabeçalho da lista, lista e barra de progresso. Somente a `.player-controls` fica fora dela.
- Os ícones Font Awesome, um por botão: `fa-solid fa-shuffle` (embaralhar), `fa-solid fa-backward-step` (anterior), `fa-solid fa-play` (play, trocado em runtime por `fa-pause`), `fa-solid fa-forward-step` (próxima), `fa-solid fa-repeat` (repetir).
- O `input[type=range]` tem `min="0" max="100" value="0" step="0.1"` — o progresso é expresso em porcentagem, não em segundos.

---

## 2. CSS

Adicione as regras abaixo ao bloco `<style is:global>` de `src/pages/index.astro`. **Transcreva literalmente**: é uma peça de skeumorfismo, e trocar uma única sombra muda o resultado. Onde há quatro `box-shadow` empilhadas, as quatro precisam existir, na ordem dada.

### 2.1 Contêiner e carcaça

```css
.now-playing { display: flex; flex-direction: column; align-items: center; min-width: 0; }
.player-shell { --jack-left: 84%; position: relative; width: min(100%, 390px); padding: 18px 18px 25px; border: 1px solid #080808; border-radius: 38px; background: linear-gradient(115deg, #161617 0%, #4b4b4e 17%, #252527 45%, #101011 100%); box-shadow: inset 1px 1px 1px rgba(255,255,255,.24), inset -6px -7px 16px rgba(0,0,0,.58), 0 34px 64px rgba(0,0,0,.7), 0 0 0 1px rgba(255,255,255,.12); }
.player-shell::before { position: absolute; inset: 7px; border: 1px solid rgba(255,255,255,.14); border-radius: 32px; content: ''; pointer-events: none; }
```

Leitura das quatro sombras da `.player-shell`, para você não trocar a ordem: (1) `inset 1px 1px 1px rgba(255,255,255,.24)` é o fio de luz na quina superior esquerda; (2) `inset -6px -7px 16px rgba(0,0,0,.58)` é a sombra interna que dá volume ao corpo; (3) `0 34px 64px rgba(0,0,0,.7)` é a sombra projetada que levanta o aparelho da página; (4) `0 0 0 1px rgba(255,255,255,.12)` é o aro claro de 1px em volta de toda a silhueta. O `::before` é a moldura interna, recuada 7px, com raio 32px (o raio externo, 38px, menos os 7px do recuo — mantenha essa relação).

A variável `--jack-left: 84%` é declarada na `.player-shell` e usada pelo jack e pela porta do jack: ela define horizontalmente onde o plugue entra no topo do aparelho. Mudá-la desloca as duas peças juntas.

### 2.2 O jack físico no topo

```css
.player-jack { position: absolute; z-index: 4; top: -39px; left: var(--jack-left); width: 18px; height: 45px; pointer-events: none; }
.player-jack-sleeve { position: absolute; top: 0; left: 1px; width: 16px; height: 20px; border: 1px solid #d5d4d0; border-radius: 4px 4px 2px 2px; background: linear-gradient(90deg, #dad9d5, #fff 42%, #d4d3cf); box-shadow: 0 2px 3px rgba(0,0,0,.38), inset 1px 0 rgba(255,255,255,.75); }
.player-jack-metal { position: absolute; top: 18px; left: 4px; width: 10px; height: 28px; border: 1px solid #d4d3cf; border-radius: 2px 2px 1px 1px; background: linear-gradient(90deg, #d8d7d3, #fff 45%, #d2d1cd); box-shadow: 1px 1px 2px rgba(0,0,0,.42); }
.player-jack-port { position: absolute; z-index: 6; top: -3px; left: calc(var(--jack-left) - 2px); width: 22px; height: 10px; border: 1px solid #070708; border-radius: 4px 4px 2px 2px; background: linear-gradient(180deg, #070708, #29292b 58%, #111113); box-shadow: inset 0 1px rgba(255,255,255,.18), 0 1px 2px rgba(0,0,0,.65); pointer-events: none; }
```

Esse conjunto é **a âncora visual do fio**: um plugue P2 branco/metálico que sai do topo direito do aparelho. A leitura de profundidade depende dos z-index: o jack (`z-index: 4`) fica acima da carcaça, e a porta preta (`z-index: 6`) fica **acima do jack**, cobrindo a base do plugue como se ele estivesse enfiado dentro do aparelho. O corpo branco (`sleeve`) fica em cima e a haste metálica (`metal`) desce por baixo dele, sobrepondo-se 2px (sleeve termina em 20px, metal começa em 18px), de modo que não haja emenda visível. Ambos os gradientes são horizontais (`90deg`) com um brilho branco no meio — é isso que faz o metal parecer cilíndrico.

O elemento `#player-jack` é lido em runtime por outro módulo (o fio Verlet) via `getBoundingClientRect()`; portanto ele **precisa** ter esse id, ficar sempre no DOM enquanto o player está visível e ter dimensões reais (não use `display: none` nem `visibility: hidden` nele).

### 2.3 A tela

```css
.ipod-screen { position: relative; z-index: 1; overflow: hidden; padding: 14px 14px 13px; border: 4px solid #101011; border-radius: 15px; background: radial-gradient(ellipse at 50% 0%, rgba(68,68,72,.42), transparent 46%), linear-gradient(155deg, #111215, #050506 72%); box-shadow: inset 0 0 0 1px rgba(255,255,255,.16), inset 0 12px 22px rgba(255,255,255,.025), 0 2px 2px rgba(255,255,255,.16); }
.ipod-screen::after { position: absolute; top: -46%; left: 9%; width: 35%; height: 130%; background: linear-gradient(110deg, transparent 15%, rgba(255,255,255,.12) 49%, transparent 51%); content: ''; opacity: .45; pointer-events: none; transform: rotate(-14deg); }
```

São **dois** gradientes de fundo empilhados (o radial de luz no topo primeiro, o linear diagonal escuro por baixo) e **três** box-shadows (o aro interno de 1px, o brilho interno superior quase imperceptível e o realce externo de 2px). O `::after` é o reflexo diagonal de vidro, girado `-14deg`; ele é maior que a tela de propósito e só aparece porque a `.ipod-screen` tem `overflow: hidden`.

Todos os blocos internos da tela levam `position: relative; z-index: 1` para ficarem acima do reflexo.

### 2.4 Blocos internos da tela

```css
.player-topline { position: relative; z-index: 1; display: flex; align-items: center; justify-content: space-between; gap: 16px; padding-bottom: 10px; border-bottom: 1px solid rgba(255,255,255,.11); color: #8b8d92; font: 8px monospace; letter-spacing: .13em; }
.player-topline b { color: #d9d9d7; font-weight: 400; }
.player-state { display: inline-flex; align-items: center; gap: 6px; color: #d8ded5; }
.player-state i { width: 5px; height: 5px; border-radius: 50%; background: #a8c66c; box-shadow: 0 0 8px #a8c66c; }
.solaris-player { position: relative; z-index: 1; height: 142px; margin: 0 -4px -5px; overflow: hidden; }
.solaris-player canvas { display: block; width: 100%; height: 100%; }
.player-identity { position: relative; z-index: 1; display: grid; grid-template-columns: 54px minmax(0, 1fr); gap: 11px; align-items: center; padding: 11px 0 10px; }
.player-cover { width: 54px; aspect-ratio: 1; margin: 0; overflow: hidden; border: 1px solid #7b7d81; border-radius: 4px; background: #050506; box-shadow: 0 3px 7px rgba(0,0,0,.55); }
.player-cover img { display: block; width: 100%; height: 100%; object-fit: cover; }
.player-heading { min-width: 0; }
.player-kicker { display: block; overflow: hidden; color: #a7a8ab; font: 8px monospace; letter-spacing: .11em; text-overflow: ellipsis; white-space: nowrap; text-transform: uppercase; }
.player-heading h2 { margin: 4px 0 0; overflow: hidden; color: #f1f0ec; font: 600 20px/.98 "Fraunces", Georgia, serif; letter-spacing: -.025em; text-overflow: ellipsis; }
.player-heading p { display: flex; flex-wrap: wrap; gap: 8px; margin: 7px 0 0; color: #86878b; font: 7px monospace; letter-spacing: .08em; }
.player-heading p span:first-child { color: #d7d7d4; }
.now-playing-track { position: relative; z-index: 1; display: flex; flex-direction: column; gap: 5px; padding: 10px 0; border-top: 1px solid rgba(255,255,255,.12); border-bottom: 1px solid rgba(255,255,255,.09); }
.now-playing-track > div, .track-list-head { display: flex; align-items: center; justify-content: space-between; gap: 12px; }
.np-label, .track-list-head { color: #a7a9ad; font: 7px monospace; letter-spacing: .12em; }
.np-index, .track-list-head span:last-child { color: #75767a; font: 7px monospace; letter-spacing: .08em; }
.np-index b { color: #d8d8d5; font-weight: 400; }
.now-playing-track strong { overflow: hidden; color: #f1f0ed; font: 500 15px/1.1 "Fraunces", Georgia, serif; font-style: italic; letter-spacing: -.01em; text-overflow: ellipsis; white-space: nowrap; }
.track-list-head { position: relative; z-index: 1; margin-top: 10px; padding-bottom: 6px; border-bottom: 1px solid rgba(255,255,255,.08); color: #93959a; }
.track-list { position: relative; z-index: 1; display: grid; gap: 3px; margin-top: 5px; max-height: 83px; overflow-y: auto; padding-right: 2px; }
.track-row { display: grid; grid-template-columns: 18px minmax(0, 1fr) 32px; gap: 5px; align-items: center; min-width: 0; padding: 6px 5px; border: 0; border-radius: 2px; color: #aaa9a8; background: transparent; cursor: pointer; text-align: left; transition: background .2s, color .2s; }
.track-row:hover, .track-row.is-active { color: #fff; background: rgba(255,255,255,.11); box-shadow: none; }
.track-row span { color: #77787c; font-size: 7px; }
.track-row strong { overflow: hidden; font: 400 11px/1 "Fraunces", Georgia, serif; text-overflow: ellipsis; white-space: nowrap; }
.track-row small { color: #85868a; font-size: 7px; text-align: right; opacity: .9; }
.progress-row { position: relative; z-index: 1; display: grid; grid-template-columns: 28px 1fr 28px; gap: 7px; align-items: center; margin-top: 9px; color: #9c9da0; font: 7px monospace; }
.progress { width: 100%; height: 12px; margin: 0; appearance: none; cursor: pointer; background: transparent; }
.progress::-webkit-slider-runnable-track { height: 2px; border: 0; background: #535458; }
.progress::-moz-range-track { height: 2px; border: 0; background: #535458; }
.progress::-webkit-slider-thumb { width: 7px; height: 7px; margin-top: -2px; appearance: none; border: 1px solid #bfc0c3; border-radius: 50%; background: #dedede; box-shadow: 0 1px 2px #000; }
.progress::-moz-range-thumb { width: 6px; height: 6px; border: 1px solid #bfc0c3; border-radius: 50%; background: #dedede; }
```

Observações que evitam divergência:
- `.solaris-player` tem `height: 142px` fixo e margens negativas `0 -4px -5px`, para o canvas sangrar levemente nas laterais e encostar no bloco de baixo. O canvas herda 100%/100% e `display: block`.
- `.player-heading h2` **não** tem `white-space: nowrap` (só `overflow: hidden` + `text-overflow: ellipsis`); já `.player-kicker`, `.now-playing-track strong` e `.track-row strong` **têm** `white-space: nowrap`.
- `.track-list` tem `max-height: 83px` com `overflow-y: auto`: a lista rola dentro da tela. Não adicione estilização de scrollbar.
- O thumb do range é diferente entre WebKit (7×7 com `margin-top: -2px` e sombra) e Firefox (6×6 sem margem e sem sombra). Mantenha essa assimetria.
- Os pseudo-seletores de range não podem ser agrupados numa mesma regra com vírgula (navegadores descartam a regra inteira); escreva-os separados, como acima.

### 2.5 A click wheel

```css
.player-controls { position: relative; z-index: 1; width: 202px; height: 202px; margin: 23px auto 0; border: 1px solid #101011; border-radius: 50%; background: radial-gradient(circle at 50% 50%, #303033 0 21%, #171719 22% 23%, transparent 24%), radial-gradient(circle at 32% 22%, #616166, #2f2f32 49%, #171719 100%); box-shadow: inset 2px 3px 5px rgba(255,255,255,.16), inset -5px -7px 9px rgba(0,0,0,.38), 0 7px 12px rgba(0,0,0,.28); }
.icon-button, .play-button { position: absolute; z-index: 2; display: grid; place-items: center; border: 0; color: #e9e9e7; background: transparent; cursor: pointer; text-shadow: 0 1px 1px #000; transition: color .2s, transform .2s; }
.icon-button:hover, .play-button:hover { color: #fff; transform: scale(1.11); }
.icon-button.is-active { color: #f2bd6e; text-shadow: 0 0 10px rgba(242,189,110,.5); }
.icon-button { width: 43px; height: 35px; font-size: 14px; }
.play-button { width: 54px; height: 54px; border: 1px solid rgba(255,255,255,.1); border-radius: 50%; color: #f3f3f0; background: radial-gradient(circle at 34% 26%, #545458, #202023 68%, #151517); box-shadow: inset 1px 2px 3px rgba(255,255,255,.16), 0 3px 7px rgba(0,0,0,.4); font-size: 17px; }
#shuffle-button { top: 8px; left: 50%; transform: translateX(-50%); font-size: 13px; } #previous-button { top: 50%; left: 8px; transform: translateY(-50%); } #next-button { top: 50%; right: 8px; transform: translateY(-50%); } #play-button { top: 50%; left: 50%; transform: translate(-50%, -50%); } #repeat-button { bottom: 8px; left: 50%; transform: translateX(-50%); font-size: 13px; }
#shuffle-button:hover, #repeat-button:hover { transform: translateX(-50%) scale(1.11); } #previous-button:hover { transform: translateY(-50%) scale(1.11); } #next-button:hover { transform: translateY(-50%) scale(1.11); } #play-button:hover { transform: translate(-50%, -50%) scale(1.08); }
```

Pontos críticos:
- São **dois** radial-gradients empilhados, nessa ordem: o primeiro desenha o furo central (disco `#303033` até 21%, um anel `#171719` de 22% a 23% e transparente a partir de 24%); o segundo, por baixo, é o corpo da roda, iluminado de cima à esquerda (`circle at 32% 22%`, de `#616166` a `#2f2f32` em 49% e `#171719` em 100%).
- São **três** box-shadows: luz interna superior esquerda, sombra interna inferior direita e sombra projetada.
- A roda tem 202×202px e `margin: 23px auto 0` — centralizada abaixo da tela.
- Os cinco botões são posicionados em cruz por `position: absolute`: shuffle no topo, previous à esquerda, play no centro, next à direita, repeat embaixo, todos a 8px da borda respectiva.
- **Os hovers repetem o translate original** (`translateX(-50%) scale(1.11)`, etc.). Se você escrever só `scale(...)` no hover, o botão pula para fora do lugar. O play cresce menos (`scale(1.08)`) que os demais (`scale(1.11)`).
- `.icon-button.is-active` (âmbar `#f2bd6e` com glow) é o estado ligado de shuffle e repeat, alternado por JS.

### 2.6 Breakpoint

Dentro do bloco `@media (max-width: 720px)` já existente (crie-o se não existir), acrescente os ajustes do player:

```css
@media (max-width: 720px) {
	.player-shell { padding: 18px; }
	.solaris-player { height: 164px; }
	.player-identity { grid-template-columns: 62px minmax(0, 1fr); gap: 14px; padding: 20px 0 17px; }
	.player-cover { width: 62px; }
	.player-heading h2 { font-size: 27px; }
}
```

No mobile a carcaça perde o padding-bottom extra (fica 18px em todos os lados), a esfera cresce para 164px, a capa vai de 54px para 62px (com o grid acompanhando) e o título do álbum sobe de 20px para 27px. A click wheel **não** muda de tamanho.

---

## 3. JavaScript: o motor de reprodução

Tudo dentro do bloco `<script>` de `src/pages/index.astro`. **Sem nenhuma biblioteca de áudio**: um único `new Audio()` e a API nativa `HTMLMediaElement`.

### 3.1 Referências e estado

```js
const playButton = document.querySelector('#play-button');
const playIcon = playButton?.querySelector('i');
const shuffleButton = document.querySelector('#shuffle-button');
const repeatButton = document.querySelector('#repeat-button');
const playerCover = document.querySelector('#player-cover');
const playerState = document.querySelector('#player-state');
const albumYear = document.querySelector('#album-year');
const trackNumber = document.querySelector('#track-number');
const trackCount = document.querySelector('#track-count');
const progressControl = document.querySelector('#progress-control');
const audio = new Audio();
const solarisCanvas = document.querySelector('#solaris-player-canvas');
const solarisPlayer = solarisCanvas ? new SolarisPlayer(solarisCanvas) : null;
solarisPlayer?.attachAudio(audio);

let albumIndex = 0;
let trackIndex = 0;
let isPlaying = false;
let shuffleEnabled = false;
let repeatEnabled = false;

const albums = catalog.albums || [];
const currentAlbum = () => albums[albumIndex];
const currentTrack = () => currentAlbum()?.tracks?.[trackIndex];
```

O `SolarisPlayer` é importado no topo do módulo: `import { SolarisPlayer } from '../scripts/solaris-player.js';`. O `attachAudio(audio)` é chamado **uma única vez**, logo após a instanciação, para que a esfera possa analisar o mesmo elemento de áudio.

### 3.2 `formatTime`

```js
function formatTime(seconds) {
	if (!Number.isFinite(seconds)) return '0:00';
	return `${Math.floor(seconds / 60)}:${String(Math.floor(seconds % 60)).padStart(2, '0')}`;
}
```

Minutos sem zero à esquerda, segundos com dois dígitos. `NaN`/`Infinity` viram `'0:00'`.

### 3.3 `updatePlayer()` — a função que redesenha tudo

```js
function updatePlayer() {
	const album = currentAlbum();
	const track = currentTrack();
	if (!album || !track) return;
	const kicker = document.querySelector('#track-kicker');
	const name = document.querySelector('#track-name');
	const albumName = document.querySelector('#album-name');
	const total = document.querySelector('#total-time');
	const trackList = document.querySelector('#track-list');
	if (playerCover) {
		playerCover.src = album.cover;
		playerCover.alt = `Capa de ${album.title}`;
	}
	if (playerState) playerState.textContent = isPlaying ? 'TOCANDO' : 'PAUSADO';
	if (albumYear) albumYear.textContent = album.year || '';
	if (trackNumber) trackNumber.textContent = String(trackIndex + 1).padStart(2, '0');
	if (trackCount) trackCount.textContent = `${String(album.tracks.length).padStart(2, '0')} FAIXAS`;
	if (kicker) kicker.textContent = album.artist;
	if (name) name.textContent = track.title;
	if (albumName) albumName.textContent = album.title;
	if (total) total.textContent = track.duration || '0:00';
	if (progressControl) progressControl.value = '0';
	if (playIcon) {
		playIcon.classList.toggle('fa-play', !isPlaying);
		playIcon.classList.toggle('fa-pause', isPlaying);
	}
	if (playButton) {
		playButton.setAttribute('aria-label', isPlaying ? 'Pausar' : 'Reproduzir');
		playButton.title = isPlaying ? 'Pausar' : 'Reproduzir';
	}
	shuffleButton?.classList.toggle('is-active', shuffleEnabled);
	repeatButton?.classList.toggle('is-active', repeatEnabled);
	shelf?.setPlayback(albumIndex, isPlaying);
	if (trackList) trackList.innerHTML = album.tracks.map((item, index) => `<button type="button" class="track-row ${index === trackIndex ? 'is-active' : ''}" data-track-index="${index}"><span>${String(index + 1).padStart(2, '0')}</span><strong>${item.title}</strong><small>${item.duration || '—'}</small></button>`).join('');
	trackList?.querySelectorAll('[data-track-index]').forEach((row) => row.addEventListener('click', () => {
		trackIndex = Number(row.dataset.trackIndex);
		loadTrack(true);
	}));
}
```

Regras de comportamento embutidas aqui:
- A lista de faixas é **reconstruída por `innerHTML` a cada chamada** e os listeners de clique são **reanexados logo em seguida**. É intencional: não tente otimizar com delegação de eventos nem preservar nós, porque a marcação `.is-active` da faixa corrente depende dessa reconstrução.
- Cada linha é um `<button>` com `data-track-index`, contendo `<span>` (número com dois dígitos), `<strong>` (título) e `<small>` (duração, ou o travessão `—` quando ausente).
- O botão play troca as classes `fa-play`/`fa-pause` no `<i>` interno e atualiza `aria-label` e `title`.
- `shelf?.setPlayback(albumIndex, isPlaying)` avisa a estante 3D qual fita está tocando (as bobinas giram quando `isPlaying` é `true`).
- `progressControl.value = '0'` zera a barra a cada troca de faixa.
- Se não houver álbum ou faixa, a função sai sem tocar em nada.

### 3.4 `loadTrack(shouldPlay)`

```js
function loadTrack(shouldPlay = false) {
	const track = currentTrack();
	if (!track) return;
	audio.src = track.src;
	audio.load();
	if (shouldPlay) {
		Promise.resolve(solarisPlayer?.prepareAudio()).then(() => audio.play()).then(() => { isPlaying = true; updatePlayer(); }).catch(() => {
			isPlaying = false;
			updatePlayer();
		});
	}
	updatePlayer();
}
```

A corrente `Promise.resolve(solarisPlayer?.prepareAudio()).then(() => audio.play())` existe porque o `AudioContext` da esfera precisa ser destravado **dentro do gesto do usuário e antes** do `play()`; o `Promise.resolve(...)` normaliza o caso em que `prepareAudio()` devolve `undefined` ou o player não existe. O `.catch()` cobre a rejeição de autoplay do navegador voltando a interface para o estado pausado — nunca deixe a UI dizendo "TOCANDO" quando o `play()` falhou. O `updatePlayer()` final roda de forma síncrona, independentemente do resultado da promessa.

### 3.5 Botão play/pause e eventos do elemento de áudio

```js
playButton?.addEventListener('click', () => {
	if (!audio.src) loadTrack();
	if (isPlaying) {
		audio.pause();
		isPlaying = false;
	} else {
		Promise.resolve(solarisPlayer?.prepareAudio()).then(() => audio.play()).then(() => { isPlaying = true; updatePlayer(); }).catch(() => {
			isPlaying = false;
			updatePlayer();
		});
	}
	updatePlayer();
});
audio.addEventListener('play', () => {
	isPlaying = true;
	solarisPlayer?.setPlaying(true);
	updatePlayer();
});
audio.addEventListener('pause', () => {
	isPlaying = false;
	solarisPlayer?.setPlaying(false);
	updatePlayer();
});
```

Os eventos nativos `play` e `pause` são a **fonte de verdade** que sincroniza a esfera: é ali, e só ali, que `solarisPlayer.setPlaying()` é chamado, de modo que qualquer origem da mudança (botão, teclado de mídia, fim de faixa) mantenha esfera, texto de estado e bobinas 3D coerentes.

### 3.6 Próxima, anterior, shuffle e repeat

```js
function getNextTrackIndex() {
	const length = currentAlbum()?.tracks?.length || 1;
	if (!shuffleEnabled || length < 2) return (trackIndex + 1) % length;
	let next = trackIndex;
	while (next === trackIndex) next = Math.floor(Math.random() * length);
	return next;
}

document.querySelector('#next-button')?.addEventListener('click', () => {
	trackIndex = getNextTrackIndex();
	loadTrack(isPlaying);
});

document.querySelector('#previous-button')?.addEventListener('click', () => {
	trackIndex = (trackIndex - 1 + (currentAlbum()?.tracks?.length || 1)) % (currentAlbum()?.tracks?.length || 1);
	loadTrack(isPlaying);
});

shuffleButton?.addEventListener('click', () => {
	shuffleEnabled = !shuffleEnabled;
	updatePlayer();
});

repeatButton?.addEventListener('click', () => {
	repeatEnabled = !repeatEnabled;
	audio.loop = repeatEnabled;
	updatePlayer();
});
```

- O shuffle **nunca devolve a faixa atual**: o `while` sorteia de novo enquanto cair no mesmo índice, e o caso de álbum com uma faixa só é tratado antes (`length < 2` cai no avanço sequencial, evitando laço infinito).
- Sem shuffle, o avanço é circular (`% length`); o retrocesso também é circular, somando `length` antes do módulo para não gerar índice negativo.
- Next e previous passam `isPlaying` para `loadTrack`, ou seja: só continuam tocando se já estavam tocando.
- Repeat é implementado pela propriedade nativa `audio.loop`, não por lógica no evento `ended`.

### 3.7 Progresso e fim de faixa

```js
audio.addEventListener('timeupdate', () => {
	const current = document.querySelector('#current-time');
	if (progressControl) progressControl.value = audio.duration ? String((audio.currentTime / audio.duration) * 100) : '0';
	if (current) current.textContent = formatTime(audio.currentTime);
});
progressControl?.addEventListener('input', () => {
	if (Number.isFinite(audio.duration) && audio.duration > 0) {
		audio.currentTime = (Number(progressControl.value) / 100) * audio.duration;
	}
});
audio.addEventListener('ended', () => {
	trackIndex = getNextTrackIndex();
	loadTrack(true);
});
```

O range guarda **porcentagem** (0–100), convertida para segundos só no momento do seek; enquanto a duração não for conhecida, ele volta para `'0'`. O `#total-time` **não** é atualizado pelo `timeupdate`: ele mostra a duração escrita no JSON do catálogo. O `ended` encadeia a próxima faixa já tocando (`loadTrack(true)`), respeitando o shuffle — e, com `repeat` ligado, o `ended` nem chega a disparar, porque `audio.loop` reinicia sozinho.

### 3.8 Inicialização

No final do bloco `<script>`, depois de todos os listeners, chame `updatePlayer()` uma vez para preencher a tela com o primeiro álbum.

---

## 4. Contratos que este componente estabelece

- **Chama para fora:** `shelf.setPlayback(albumIndex, isPlaying)` a cada `updatePlayer()`; `solarisPlayer.setPlaying(boolean)` nos eventos `play`/`pause`; `solarisPlayer.prepareAudio()` antes de todo `audio.play()`; `solarisPlayer.attachAudio(audio)` uma vez na inicialização.
- **Expõe para fora:** o elemento `#player-jack`, cuja posição na tela (`getBoundingClientRect()`) é lida por outro módulo para ancorar um fio desenhado em SVG; o `<canvas id="solaris-player-canvas">`, consumido pelo `SolarisPlayer`; e as funções `loadTrack()` / `updatePlayer()`, chamadas pela navegação entre telas quando um álbum é aberto ou trocado.
- **Não** implemente: a visualização dentro do canvas Solaris, o fio que sai do jack, a estante 3D ou o roteamento entre coleção e detalhe — tudo isso vem de outros prompts.

Ao terminar, verifique: a carcaça tem quatro box-shadows; a tela tem dois gradientes de fundo, três box-shadows e o reflexo a -14deg; a click wheel tem dois radial-gradients e três box-shadows; os cinco hovers dos botões preservam seus translates; e os três pseudo-elementos de range estão em regras separadas.

---
`````

Física SVG

## Prompt 6 — O Fio Verlet 3D-para-DOM

Simulação de cabo elástico em SVG ligando o ponto 3D do conector da fita cassete ao conector P2 do player no DOM, unindo o mundo WebGL ao documento HTML.

1. 

  Prompt de física

#### Fio Verlet Conectando WebGL e DOM (tape-cable.js)

  Implementação de simulação física de partículas por Verlet, gravidade, restrições de distância e projeção de coordenadas 3D para o plano 2D da viewport.

  

  

  Prompt de Código

  

`````
# Prompt 6 — O fio Verlet que liga a fita 3D ao iPod

Você está construindo o projeto "Spotify 3D", um site Astro com uma estante 3D de fitas cassete (Three.js) e um player estilo iPod em HTML/CSS ao lado. Os prompts 1 a 5 já foram executados: a fundação Astro, a fita 3D, a tela de coleção, a tela de detalhe e o player iPod já existem. Falta a peça que amarra os dois mundos: **um cabo de áudio simulado com física de Verlet, desenhado em SVG, que sai do conector da fita cassete renderizada em WebGL e termina no plugue P2 do iPod, que é um elemento do DOM**. Esse é o ponto do design: um extremo do fio vive no mundo 3D e o outro no mundo do documento, e mesmo assim eles parecem fisicamente conectados.

Crie o arquivo `src/scripts/tape-cable.js` e faça a fiação em `src/pages/index.astro` (markup SVG, CSS e instanciação).

## 1. Dependências que já existem (use, não recrie)

- `src/scripts/tape-shelf.js` exporta `createTapeShelf(...)`, e o objeto retornado tem o método **`getFocusedCableAnchor()`**, que devolve `{ x, y }` em coordenadas de tela (pixels do viewport, mesmo referencial de `clientX`/`clientY`) ou `null`. Internamente ele parte de um `THREE.Group` posicionado no conector da fita em foco e faz:

  ```js
  const point = anchor.getWorldPosition(cableWorldPoint).project(camera);
  const rect = renderer.domElement.getBoundingClientRect();
  return {
    x: rect.left + (point.x + 1) * 0.5 * rect.width,
    y: rect.top + (1 - point.y) * 0.5 * rect.height,
  };
  ```

  Ou seja: posição no mundo → projeção NDC pela câmera → conversão para pixels usando o retângulo do canvas. Devolve `null` quando não se está em modo detalhe ou quando não há fita em foco. Se esse método ainda não existir no seu `tape-shelf.js`, implemente-o exatamente assim.
- `src/pages/index.astro` já tem o player iPod com o elemento `<span class="player-jack" id="player-jack">`, o plugue metálico branco que sai do topo da carcaça.

## 2. `src/scripts/tape-cable.js`

### 2.1 Constantes de módulo

```js
const NODE_COUNT = 22;
const GRAVITY = 760;
const ITERATIONS = 7;
const CABLE_SLACK = 1.34;
```

`NODE_COUNT = 22` é o número de nós da corda (contando as duas pontas). `GRAVITY = 760` é aceleração em pixels por segundo ao quadrado. `ITERATIONS = 7` é o número de passadas do solver de distância por frame. `CABLE_SLACK = 1.34` significa que o fio tem 34% mais comprimento do que a distância em linha reta entre as pontas — é isso que produz a barriga pendurada.

### 2.2 Funções auxiliares de módulo

```js
function pointDistance(a, b) {
	return Math.hypot(a.x - b.x, a.y - b.y);
}

function closestNode(points, point) {
	let closest = 1;
	let distance = Infinity;
	for (let index = 1; index < points.length - 1; index += 1) {
		const candidate = pointDistance(points[index], point);
		if (candidate < distance) {
			distance = candidate;
			closest = index;
		}
	}
	return { index: closest, distance };
}
```

`closestNode` percorre de `1` até `points.length - 2`, isto é, **ignora as duas extremidades** — elas são presas e não podem ser agarradas.

### 2.3 A classe

Exporte `class TapeCable` (exportação nomeada, o arquivo é um módulo ESM sem default export). O construtor:

```js
export class TapeCable {
	constructor({ svg, getTapeAnchor, getPlayerAnchor }) {
		this.svg = svg;
		this.getTapeAnchor = getTapeAnchor;
		this.getPlayerAnchor = getPlayerAnchor;
		this.path = svg?.querySelector('.cable-main');
		this.shadow = svg?.querySelector('.cable-shadow');
		this.active = false;
		this.points = [];
		this.previous = [];
		this.pointer = { x: 0, y: 0, vx: 0, vy: 0, active: false };
		this.grabIndex = null;
		this.lastTime = performance.now();
		this.frame = null;
		this.render = this.render.bind(this);
		this.handlePointerMove = this.handlePointerMove.bind(this);
		this.handlePointerDown = this.handlePointerDown.bind(this);
		this.handlePointerUp = this.handlePointerUp.bind(this);
		window.addEventListener('pointermove', this.handlePointerMove, { passive: true });
		window.addEventListener('pointerdown', this.handlePointerDown, { passive: true });
		window.addEventListener('pointerup', this.handlePointerUp, { passive: true });
		window.addEventListener('pointercancel', this.handlePointerUp, { passive: true });
	}
	// ... setActive, getAnchors, reset, handlePointer*, step, draw, render, destroy
}
```

Os quatro listeners são registrados **em `window`** (não no SVG, que tem `pointer-events: none`) e todos com `{ passive: true }`. Os quatro métodos são vinculados com `bind(this)` no construtor porque são usados como callbacks soltos — e é essa referência vinculada que `destroy()` remove.

`setActive(active)`:

```js
setActive(active) {
	this.active = Boolean(active);
	this.svg?.classList.toggle('is-active', this.active);
	if (this.active && this.frame === null) {
		this.lastTime = performance.now();
		this.frame = requestAnimationFrame(this.render);
	}
}
```

Ao ativar, o relógio é rezerado antes do primeiro frame (senão o primeiro `delta` seria gigante) e o laço só é iniciado se não houver um frame pendente. Ao desativar, nada é cancelado explicitamente: o próprio `render` verifica `this.active` e para.

`getAnchors()` chama as duas funções injetadas e devolve `{ tape, player }` **somente se ambas retornarem algo truthy**; caso contrário `null`. É assim que o fio simplesmente não desenha quando não há fita em foco.

```js
getAnchors() {
	const tape = this.getTapeAnchor?.();
	const player = this.getPlayerAnchor?.();
	return tape && player ? { tape, player } : null;
}
```

`reset({ tape, player })` inicializa a corda como um segmento reto entre as âncoras somado a **uma barriga senoidal de 82px**:

```js
reset({ tape, player }) {
	this.points = Array.from({ length: NODE_COUNT }, (_, index) => {
		const progress = index / (NODE_COUNT - 1);
		return {
			x: tape.x + (player.x - tape.x) * progress,
			y: tape.y + (player.y - tape.y) * progress + Math.sin(Math.PI * progress) * 82,
		};
	});
	this.previous = this.points.map((point) => ({ ...point }));
}
```

O `Math.sin(Math.PI * progress)` vale 0 nas pontas e 1 no meio; como `y` cresce para baixo, a corda já nasce pendurada. `this.previous` começa idêntico a `this.points` (velocidade inicial zero).

### 2.4 Ponteiro

```js
handlePointerMove(event) {
	const next = { x: event.clientX, y: event.clientY };
	this.pointer.vx = next.x - this.pointer.x;
	this.pointer.vy = next.y - this.pointer.y;
	this.pointer.x = next.x;
	this.pointer.y = next.y;
	this.pointer.active = true;
}

handlePointerDown(event) {
	if (!this.active || this.points.length < 3) return;
	const hit = closestNode(this.points, event);
	if (hit.distance > 22) return;
	this.grabIndex = hit.index;
	this.pointer.x = event.clientX;
	this.pointer.y = event.clientY;
	this.pointer.vx = 0;
	this.pointer.vy = 0;
}

handlePointerUp() {
	this.grabIndex = null;
}
```

A velocidade do ponteiro é a diferença **por evento**, em pixels, não normalizada por tempo. O raio de agarre é de **22px**: cliques mais longe que isso do nó mais próximo não pegam o fio (e, como o SVG tem `pointer-events: none`, esses cliques seguem para a página normalmente). Ao agarrar, a velocidade do ponteiro é zerada para o fio não sair arremessado. Note que `closestNode(this.points, event)` recebe o próprio `PointerEvent`, que já expõe `.x`/`.y` equivalentes a `clientX`/`clientY` — mantenha assim.

### 2.5 `step(anchors, delta)` — integração e restrições

Assinatura: `step(anchors, delta) { ... }`. Primeiro, `if (this.points.length !== NODE_COUNT) this.reset(anchors);` — é isso que reinicializa a corda na primeira execução e sempre que a contagem de nós divergir.

Depois, **prenda as duas extremidades** nas âncoras e sincronize as posições anteriores delas, para que não acumulem velocidade:

```js
const { tape, player } = anchors;
const first = this.points[0];
const last = this.points.at(-1);
first.x = tape.x;
first.y = tape.y;
last.x = player.x;
last.y = player.y;
this.previous[0] = { ...first };
this.previous[this.previous.length - 1] = { ...last };
```

Em seguida, a **integração de Verlet** para os nós internos (índices 1 a `length - 2`):

```js
for (let index = 1; index < this.points.length - 1; index += 1) {
	const point = this.points[index];
	const prior = this.previous[index];
	const velocityX = (point.x - prior.x) * 0.985;
	const velocityY = (point.y - prior.y) * 0.985;
	prior.x = point.x;
	prior.y = point.y;
	point.x += velocityX;
	point.y += velocityY + GRAVITY * delta * delta;
	if (this.grabIndex === index) {
		point.x = this.pointer.x;
		point.y = this.pointer.y;
		prior.x = point.x - this.pointer.vx * 1.8;
		prior.y = point.y - this.pointer.vy * 1.8;
	} else if (this.pointer.active) {
		const distance = pointDistance(point, this.pointer);
		if (distance < 105) {
			const pull = (1 - distance / 105) * 0.12;
			point.x += this.pointer.vx * pull;
			point.y += this.pointer.vy * pull;
		}
	}
}
```

Detalhes que definem o "toque" do fio:
- A velocidade é a diferença entre posição atual e anterior multiplicada por **0.985** (amortecimento do ar). A posição anterior é atualizada **antes** de mover o ponto — essa ordem é a integração de Verlet correta.
- A gravidade entra como `GRAVITY * delta * delta`, só em `y`.
- O nó agarrado é **fixado** no ponteiro, e sua posição anterior é reescrita como `posição - velocidadeDoPonteiro * 1.8`: ao soltar, o fio herda um chicote proporcional ao movimento da mão.
- Os demais nós sofrem uma **repulsão suave** dentro de um raio de **105px**, com força `(1 - distância / 105) * 0.12` aplicada sobre a velocidade do ponteiro — o fio balança quando o mouse passa perto, sem ser agarrado. Isso só acontece se o ponteiro já se moveu ao menos uma vez (`pointer.active`).

Por fim, a **relaxação de distância**:

```js
const directDistance = pointDistance(tape, player);
const segmentLength = Math.max(13, (directDistance * CABLE_SLACK) / (NODE_COUNT - 1));
for (let iteration = 0; iteration < ITERATIONS; iteration += 1) {
	this.points[0].x = tape.x;
	this.points[0].y = tape.y;
	this.points.at(-1).x = player.x;
	this.points.at(-1).y = player.y;
	for (let index = 0; index < this.points.length - 1; index += 1) {
		const a = this.points[index];
		const b = this.points[index + 1];
		const dx = b.x - a.x;
		const dy = b.y - a.y;
		const distance = Math.max(Math.hypot(dx, dy), 0.001);
		const correction = ((distance - segmentLength) / distance) * 0.5;
		const offsetX = dx * correction;
		const offsetY = dy * correction;
		if (index !== 0) {
			a.x += offsetX;
			a.y += offsetY;
		}
		if (index + 1 !== this.points.length - 1) {
			b.x -= offsetX;
			b.y -= offsetY;
		}
	}
}
```

Pontos essenciais: o comprimento de segmento é recalculado **a cada frame** a partir da distância direta entre as âncoras multiplicada por `CABLE_SLACK` e dividida por `NODE_COUNT - 1` (21 segmentos), com piso de **13px** para o fio não colapsar quando fita e iPod estiverem quase colados. As âncoras são re-fixadas **no início de cada uma das 7 iterações**. A correção de `0.5` é dividida entre os dois pontos do segmento, mas **as extremidades nunca são movidas** — daí os testes `index !== 0` e `index + 1 !== this.points.length - 1`. O `Math.max(..., 0.001)` evita divisão por zero quando dois nós coincidem.

### 2.6 `draw()` — o path SVG

```js
draw() {
	if (!this.path || this.points.length < 2) return;
	let d = `M ${this.points[0].x.toFixed(1)} ${this.points[0].y.toFixed(1)}`;
	for (let index = 1; index < this.points.length - 1; index += 1) {
		const point = this.points[index];
		const next = this.points[index + 1];
		const midpointX = (point.x + next.x) * 0.5;
		const midpointY = (point.y + next.y) * 0.5;
		d += ` Q ${point.x.toFixed(1)} ${point.y.toFixed(1)} ${midpointX.toFixed(1)} ${midpointY.toFixed(1)}`;
	}
	const end = this.points.at(-1);
	d += ` T ${end.x.toFixed(1)} ${end.y.toFixed(1)}`;
	this.path.setAttribute('d', d);
	this.shadow?.setAttribute('d', d);
}
```

A curva é a técnica clássica de suavização: cada nó interno vira o **ponto de controle** de uma quadrática cujo destino é o **ponto médio** entre ele e o próximo. O fecho usa `T` (quadrática suave, refletindo o controle anterior) até a última âncora, garantindo que o fio chegue exatamente no plugue sem quina. Todos os números são arredondados com **uma casa decimal** (`toFixed(1)`) — isso reduz o tamanho do atributo e o trabalho de reparse, e não é opcional. O **mesmo** `d` é aplicado aos dois paths (traço e sombra).

### 2.7 `render(now)` e `destroy()`

```js
render(now) {
	this.frame = null;
	if (!this.active) return;
	const anchors = this.getAnchors();
	if (anchors) {
		this.step(anchors, Math.min(0.028, (now - this.lastTime) / 1000));
		this.draw();
	}
	this.pointer.vx *= 0.83;
	this.pointer.vy *= 0.83;
	this.lastTime = now;
	this.frame = requestAnimationFrame(this.render);
}

destroy() {
	if (this.frame !== null) cancelAnimationFrame(this.frame);
	window.removeEventListener('pointermove', this.handlePointerMove);
	window.removeEventListener('pointerdown', this.handlePointerDown);
	window.removeEventListener('pointerup', this.handlePointerUp);
	window.removeEventListener('pointercancel', this.handlePointerUp);
}
```

O `delta` é o tempo real do frame em segundos, **limitado a 0.028** (~36 fps): sem esse teto, voltar de uma aba em segundo plano explodiria a simulação. A velocidade do ponteiro é amortecida em **0.83 por frame**, de modo que o empurrão do mouse decai suavemente quando ele para. O `lastTime` é atualizado mesmo quando não há âncoras. `this.frame = null` no começo e reatribuído no fim mantém coerente a checagem de `setActive`.

## 3. Fiação em `src/pages/index.astro`

### 3.1 Markup

Como filho direto de `<div id="app">`, antes do `<header class="topbar">`:

```html
<svg id="cassette-cable" aria-hidden="true">
	<path class="cable-shadow"></path>
	<path class="cable-main"></path>
</svg>
```

A sombra vem **antes** do traço principal na ordem do documento, para ficar por baixo.

### 3.2 CSS

No bloco `<style is:global>`:

```css
/* The cable lives behind the WebGL cassette and iPod. It can be seen in the
 * open space between them, but is naturally occluded where it passes through
 * either object instead of being painted over their surfaces. */
#cassette-cable { position: fixed; z-index: 1; inset: 0; width: 100%; height: 100%; overflow: visible; pointer-events: none; opacity: 0; transition: opacity .45s ease; }
#cassette-cable.is-active { opacity: 1; }
.cable-shadow { fill: none; stroke: rgba(0, 0, 0, .52); stroke-linecap: round; stroke-width: 7px; filter: blur(2px); }
.cable-main { fill: none; stroke: #f4f0e8; stroke-linecap: round; stroke-width: 3.5px; filter: drop-shadow(0 1px 0 rgba(255,255,255,.7)) drop-shadow(0 5px 5px rgba(0,0,0,.5)); }
```

O `z-index: 1` é deliberado e **não** deve ser aumentado: o canvas WebGL da estante e o player iPod estão em `z-index: 2` (dentro de `.workspace`), então o fio passa **por trás** deles. O resultado é que ele aparece no vão entre a fita e o aparelho e some ao "entrar" em cada um — uma oclusão de graça, sem máscara. O SVG é `position: fixed` cobrindo o viewport inteiro, com `overflow: visible` (o path pode sair da caixa durante um arrasto), `pointer-events: none` (o SVG nunca rouba cliques da página) e aparece/desaparece por transição de opacidade de `.45s` controlada pela classe `is-active`.

O traço tem duas camadas: uma sombra preta de 7px desfocada em 2px, e o cabo em si, marfim `#f4f0e8` de 3.5px, com um brilho de 1px no topo e uma sombra projetada difusa. Ambos com `fill: none` e `stroke-linecap: round`.

### 3.3 Instanciação

No bloco `<script>`, importe e crie a instância depois que a estante existir:

```js
import { TapeCable } from '../scripts/tape-cable.js';

const cassetteCable = document.querySelector('#cassette-cable');
const playerJack = document.querySelector('#player-jack');
let tapeCable = null;

if (shelf && cassetteCable && playerJack) {
	tapeCable = new TapeCable({
		svg: cassetteCable,
		getTapeAnchor: () => shelf.getFocusedCableAnchor(),
		getPlayerAnchor: () => {
			const rect = playerJack.getBoundingClientRect();
			// The flexible cable meets the top of the rigid plug sleeve, not the
			// iPod body underneath it.
			return { x: rect.left + rect.width / 2, y: rect.top + 2 };
		},
	});
}
```

A âncora do lado do iPod é o **centro horizontal do `#player-jack` e 2px abaixo do seu topo** — ou seja, a ponta superior do plugue rígido, não o corpo do aparelho. Os `+2` importam: sem eles o fio nasce fora da luva metálica e a emenda fica visível.

E ligue o ciclo de vida:
- ao abrir um álbum (entrar no modo detalhe): `tapeCable?.setActive(true);`
- ao fechar o álbum (voltar para a coleção): `tapeCable?.setActive(false);`
- no `pagehide` não persistido, junto dos outros `destroy()` da aplicação: `tapeCable?.destroy();`

## 4. API pública resumida

```js
const cable = new TapeCable({ svg, getTapeAnchor, getPlayerAnchor });
cable.setActive(true);   // liga o rAF e faz o fade-in via classe is-active
cable.setActive(false);  // fade-out; o laço para no próximo frame
cable.destroy();         // cancela o frame e remove os 4 listeners de ponteiro
```

`getTapeAnchor` e `getPlayerAnchor` são funções sem argumentos que devolvem `{ x, y }` em pixels do viewport ou algo falsy. Enquanto qualquer uma delas devolver falsy, o fio simplesmente não é redesenhado (o último `d` permanece, mas o SVG está com opacidade 0 nesse cenário).

Ao terminar, confira os valores: `NODE_COUNT = 22`, `GRAVITY = 760`, `ITERATIONS = 7`, `CABLE_SLACK = 1.34`, amortecimento `0.985`, delta máximo `0.028`, piso de segmento `13`, correção `0.5`, raio de agarre `22`, multiplicador de arremesso `1.8`, raio de repulsão `105`, força `0.12`, decaimento do ponteiro `0.83`, barriga inicial `82`, `toFixed(1)` no path.
`````

Materiais · Aula 4

# Fundo Fluted Veil & Esfera Solaris

Extração dinâmica de paleta cromática via Canvas, shader GLSL de vidro canelado em tela cheia (*Fluted Veil*) e visualizador de áudio esférico reativo com Web Audio API e ruído simplex.Shader GLSL

## Prompt 7 — Fundo 'Fluted Veil' e Paleta Dinâmica

Shader GLSL fullscreen de vidro canelado animado com cores extraídas dinamicamente dos pixels da capa do álbum selecionado via Canvas.

1. 

  Prompt de shaders

#### Fluted Veil & Extração de Paleta (color-palette.js)

  Extração cromática da capa para gerar tint e iluminação, alimentando o shader de colunas verticais de vidro com refração térmica animada.

  

  

  Prompt de Código

  

`````
# Prompt 7 — Fundo "Fluted Veil" e a paleta extraída da capa

Você está continuando a construção do projeto Astro **Spotify 3D** (uma estante 3D de fitas cassete com Three.js). Os prompts 1 a 6 já foram executados: o projeto Astro existe, a dependência `three` (versão `^0.185.1`) já está instalada, o catálogo `src/data/albums.json` já existe, a página `src/pages/index.astro` já existe com o markup, o CSS e o `<script>` de controle, e a estante 3D e o player já estão funcionando. Sua tarefa agora é criar dois módulos novos e integrá-los.

O objetivo desta etapa: **o fundo da tela inteira muda de cor conforme a fita escolhida**. Quando o usuário abre um álbum, a capa daquele álbum é analisada, dela é extraída uma paleta de três cores, e essa paleta alimenta um shader GLSL de tela cheia que desenha um "véu canelado" (vidro fluted) atrás de tudo — colunas verticais de vidro que refratam um campo de calor animado. Cada fita produz um fundo diferente.

---

## 1. Arquivo `src/scripts/color-palette.js`

Crie exatamente este módulo. Ele extrai a paleta dominante de uma imagem de capa.

```js
import { Color } from 'three';

const DEFAULT_PALETTE = { top: '#ff6b3d', bottom: '#3366ff', accent: '#f4b45d' };

function colorDistance(a, b) {
	return Math.sqrt(((a.r - b.r) ** 2) + ((a.g - b.g) ** 2) + ((a.b - b.b) ** 2));
}

/** Extract a contrast-friendly palette from the active cassette cover. */
export function extractCoverPalette(src, fallback = {}) {
	const fallbackPalette = { ...DEFAULT_PALETTE, ...fallback };
	if (!src) return Promise.resolve(fallbackPalette);
	return new Promise((resolve) => {
		const image = new Image();
		image.decoding = 'async';
		image.onload = () => {
			try {
				const size = 48;
				const canvas = document.createElement('canvas');
				canvas.width = size;
				canvas.height = size;
				const context = canvas.getContext('2d', { willReadFrequently: true });
				if (!context) throw new Error('Canvas de paleta indisponível');
				context.drawImage(image, 0, 0, size, size);
				const pixels = context.getImageData(0, 0, size, size).data;
				const buckets = new Map();
				for (let index = 0; index < pixels.length; index += 4) {
					if (pixels[index + 3] < 128) continue;
					const red = Math.min(255, Math.round(pixels[index] / 24) * 24);
					const green = Math.min(255, Math.round(pixels[index + 1] / 24) * 24);
					const blue = Math.min(255, Math.round(pixels[index + 2] / 24) * 24);
					const color = new Color(`rgb(${red}, ${green}, ${blue})`);
					const max = Math.max(red, green, blue);
					const min = Math.min(red, green, blue);
					const saturation = max ? (max - min) / max : 0;
					const key = `${red},${green},${blue}`;
					const bucket = buckets.get(key) || { color, count: 0, saturation };
					bucket.count += 1;
					buckets.set(key, bucket);
				}
				const ranked = [...buckets.values()].sort((a, b) => {
					const scoreA = a.count * (0.7 + a.saturation * 1.1);
					const scoreB = b.count * (0.7 + b.saturation * 1.1);
					return scoreB - scoreA;
				});
				const selected = [];
				for (const candidate of ranked) {
					if (selected.every((item) => colorDistance(item.color, candidate.color) > 0.16)) selected.push(candidate);
					if (selected.length === 4) break;
				}
				if (!selected.length) throw new Error('Paleta vazia');
				const byLightness = [...selected].sort((a, b) => a.color.getHSL({}).l - b.color.getHSL({}).l);
				const darkest = byLightness[0].color;
				const brightest = byLightness.at(-1).color;
				const accent = selected.find((item) => item.saturation > 0.26)?.color || brightest;
				resolve({ top: `#${brightest.getHexString()}`, bottom: `#${darkest.getHexString()}`, accent: `#${accent.getHexString()}` });
			} catch {
				resolve(fallbackPalette);
			}
		};
		image.onerror = () => resolve(fallbackPalette);
		image.src = src;
	});
}
```

Pontos que precisam ser respeitados literalmente, porque cada um muda o resultado visual:

- O canvas de amostragem tem **48 × 48** pixels. A capa inteira é reescalada para esse tamanho com `drawImage(image, 0, 0, 48, 48)`; nunca leia o bitmap em tamanho natural. O contexto 2D é criado com `{ willReadFrequently: true }` porque `getImageData` é chamado logo em seguida.
- Pixels com alfa abaixo de **128** são descartados.
- Cada canal é quantizado em **passos de 24** (`Math.round(canal / 24) * 24`, com teto em 255). Isso reduz milhares de tons a poucas dezenas de baldes; o passo 24 é o que decide o quão "grosseira" é a paleta — não troque por 16 nem por 32.
- A chave do balde é a string `"r,g,b"` do valor quantizado. Cada balde guarda um `Color` do Three.js (que já converte de sRGB para o espaço linear interno da biblioteca), o `count` acumulado e a `saturation` calculada no espaço 0–255 como `(max - min) / max` (zero quando `max` é zero).
- A ordenação é por `count * (0.7 + saturation * 1.1)`, decrescente. Ou seja: frequência é a base, mas cores saturadas ganham até 1.8× de peso, de modo que um vermelho vibrante minoritário possa vencer um cinza majoritário.
- A seleção percorre o ranking e só aceita um candidato se ele estiver a uma **distância euclidiana RGB maior que 0.16** de *todas* as cores já selecionadas (a distância é medida sobre os componentes `r`,`g`,`b` normalizados 0–1 do `Color` do Three.js). Para no máximo **4** cores.
- Se nenhuma cor sobreviveu, lança e cai no fallback.
- As selecionadas são reordenadas por **lightness** (`color.getHSL({}).l`, crescente). `bottom` é a mais escura, `top` é a mais clara.
- `accent` é **a primeira cor do ranking original (não do ordenado por lightness)** cuja saturação passa de **0.26**; se nenhuma passar, o accent é a mais clara.
- Qualquer erro — canvas indisponível, imagem de outra origem que suja o canvas (`getImageData` lança `SecurityError`), paleta vazia, `onerror` da imagem — resolve com o `fallbackPalette`, nunca rejeita. A função **sempre** devolve uma Promise resolvida com `{ top, bottom, accent }` em hexadecimal com `#`.
- A paleta padrão do módulo é `{ top: '#ff6b3d', bottom: '#3366ff', accent: '#f4b45d' }` e o segundo argumento `fallback` é mesclado por cima dela (`{ ...DEFAULT_PALETTE, ...fallback }`).

---

## 2. Arquivo `src/scripts/fluted-background.js`

Crie exatamente este módulo.

### 2.1 Imports e constantes

```js
import {
	Color,
	Mesh,
	OrthographicCamera,
	PlaneGeometry,
	Scene,
	ShaderMaterial,
	SRGBColorSpace,
	Vector2,
	WebGLRenderer,
} from 'three';

const DEFAULT_PALETTE = { top: '#6fbd64', accent: '#36a84a', bottom: '#0d4f2c' };
const MAX_PIXEL_RATIO = 1.5;
const TARGET_FRAME_INTERVAL = 1000 / 30;
```

Atenção: a paleta padrão **deste** módulo é verde e é diferente da paleta padrão de `color-palette.js`. Ela só aparece antes da primeira chamada de `setPalette`, e serve de base para o merge `{ ...DEFAULT_PALETTE, ...palette }` (assim uma paleta parcial nunca deixa um uniform indefinido). Mantenha os dois valores diferentes exatamente como está.

### 2.2 O mapeamento da paleta para as 7 cores do gradiente térmico

Este é o coração do "muda de cor conforme a fita". O shader não recebe as três cores da capa: ele recebe **sete** cores, que são os sete degraus de uma rampa térmica (do vazio frio ao branco quente). As três cores da capa são interpoladas entre si para gerar essas sete. Como todas as sete derivam de `top`/`bottom`/`accent`, trocar de fita reescreve a rampa inteira e o fundo inteiro muda de tonalidade sem que a estrutura do desenho mude.

```js
function variantPalette(palette) {
	const deep = new Color(palette.bottom);
	const mid = new Color(palette.accent);
	const top = new Color(palette.top);
	return {
		voidColor: deep.clone().multiplyScalar(0.3),
		plum: deep.clone().lerp(mid, 0.22),
		lavender: mid.clone().lerp(top, 0.2),
		mauve: mid.clone().lerp(top, 0.52),
		deep,
		red: mid.clone().lerp(top, 0.45),
		hot: top.clone().lerp(new Color('#ffffff'), 0.24),
	};
}
```

Leitura degrau a degrau:

- `voidColor` = `bottom` multiplicado por **0.3** — quase preto, tingido pela cor escura da capa. É o fundo das regiões frias.
- `plum` = `bottom` interpolado **22%** na direção do `accent`.
- `lavender` = `accent` interpolado **20%** na direção do `top`.
- `mauve` = `accent` interpolado **52%** na direção do `top`.
- `deep` = o `bottom` puro. Note que ele reaparece **no meio** da rampa (posição 5 de 7), não no começo — é o que cria o "vinco" escuro no miolo do gradiente.
- `red` = `accent` interpolado **45%** na direção do `top`. Fica entre `lavender` e `mauve` em termos de mistura, mas ocupa a faixa quente da rampa.
- `hot` = `top` interpolado **24%** na direção do branco puro — o topo incandescente.

Use `clone()` antes de cada `lerp`/`multiplyScalar`, senão você muta `deep`, `mid` e `top` em cascata. `deep` é o único devolvido sem clone, e é devolvido depois que `plum` já usou sua cópia.

### 2.3 Os shaders — transcreva literalmente

Vertex shader (um quad de tela cheia; a posição já vem em espaço de clipe porque a geometria é um plano 2×2 e a câmera é ortográfica de -1 a 1):

```js
const vertexShader = /* glsl */ `
	void main() { gl_Position = vec4(position.xy, 0.0, 1.0); }
`;
```

Fragment shader — copie caractere por caractere:

```js
// Fluted Veil keeps the original vertical-lens character, but folds the field
// with three compact FBM passes instead of recomputing five warped fields per pixel.
const fragmentShader = /* glsl */ `
	precision highp float;
	#define PI 3.14159265
	uniform vec2 uRes;
	uniform float uTime;
	uniform vec3 ucVoid, ucPlum, ucLav, ucMauve, ucDeep, ucRed, ucHot;

	float hash(vec2 p) { p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
	float noise(vec2 p) {
		vec2 i = floor(p), f = fract(p); float a = hash(i), b = hash(i + vec2(1.0, 0.0)), c = hash(i + vec2(0.0, 1.0)), d = hash(i + vec2(1.0, 1.0));
		vec2 u = f * f * (3.0 - 2.0 * f); return mix(mix(a, b, u.x), mix(c, d, u.x), u.y);
	}
	float fbm(vec2 p) {
		float sum = 0.0, amplitude = 0.5;
		for (int i = 0; i < 4; i++) { sum += amplitude * noise(p); p = p * 2.02 + vec2(11.3, 7.7); amplitude *= 0.5; }
		return sum;
	}
	vec3 heatRamp(float heat) {
		heat = clamp(heat, 0.0, 1.0); vec3 color = ucVoid;
		color = mix(color, ucPlum, smoothstep(0.00, 0.16, heat));
		color = mix(color, ucLav, smoothstep(0.16, 0.40, heat));
		color = mix(color, ucMauve, smoothstep(0.40, 0.55, heat));
		color = mix(color, ucDeep, smoothstep(0.55, 0.68, heat));
		color = mix(color, ucRed, smoothstep(0.68, 0.84, heat));
		return mix(color, ucHot, smoothstep(0.84, 1.00, heat));
	}
	float fieldHeat(vec2 uv) {
		vec2 p = uv - 0.5; p.x *= uRes.x / uRes.y; p *= 2.3;
		float t = uTime * 0.08; vec2 fp = p + vec2(0.0, t * 0.4);
		vec2 warp = vec2(fbm(fp * 1.68), fbm(fp * 1.68 + vec2(3.1, 1.7)));
		float n = fbm(fp * 1.68 + (warp - 0.5) * 1.0);
		float bend = (n * 2.0 - 1.0) * 4.75 + sin(p.x * 1.7 + t) * 0.8;
		float wave = sin(p.y * 6.5 + bend + uTime * 0.34);
		float ridge = pow(max(0.0, 1.0 - abs(wave)), 2.5);
		return 0.1 + (n - 0.5) * 2.0 + ridge * 0.43 + 0.59 * (1.0 - uv.x);
	}
	void main() {
		vec2 uv = gl_FragCoord.xy / uRes;
		float flute = uv.x * 44.0; float fluteIndex = floor(flute); float lens = fract(flute) - 0.5;
		float jitter = (hash(vec2(fluteIndex, 7.3)) - 0.5) * 0.4;
		float refraction = (-sin(lens * PI) * 0.9) / 44.0;
		vec2 sampleUv = uv + vec2(refraction + jitter / 44.0, 0.0);
		vec3 color = heatRamp(fieldHeat(sampleUv)) * 0.89;
		float edge = abs(lens) * 2.0;
		float groove = smoothstep(0.6, 1.0, edge);
		color *= 1.0 - 0.53 * groove;
		float seam = smoothstep(0.86, 1.0, edge);
		color += seam * 0.25 * vec3(1.0, 0.93, 0.9);
		color += (hash(gl_FragCoord.xy + uTime) - 0.5) * 0.055;
		gl_FragColor = vec4(color, 1.0);
	}
`;
```

Notas de execução para você não "melhorar" nada por engano:

- Os sete uniforms de cor são declarados numa única linha `uniform vec3 ucVoid, ucPlum, ucLav, ucMauve, ucDeep, ucRed, ucHot;` — os nomes exatos importam porque o JS os referencia por esses nomes.
- `hash` é um hash de duas dimensões por `fract`; `noise` é value-noise bilinear com suavização `f*f*(3-2f)`; `fbm` são **4 oitavas** com amplitude inicial 0.5 caindo pela metade e o domínio multiplicado por **2.02** mais o deslocamento `vec2(11.3, 7.7)` a cada oitava (o offset é o que quebra o alinhamento de padrões entre oitavas).
- `heatRamp` empilha **6** `mix` sobre a cor base `ucVoid`, com os `smoothstep` nos limiares **0.00/0.16 · 0.16/0.40 · 0.40/0.55 · 0.55/0.68 · 0.68/0.84 · 0.84/1.00**. Cada degrau sobrescreve o anterior progressivamente; é essa cascata (e não uma interpolação por segmentos) que dá o aspecto de metal aquecido.
- `fieldHeat` centraliza o UV, corrige o aspecto pela razão `uRes.x / uRes.y` e amplia por **2.3**. O tempo entra em duas velocidades: `t = uTime * 0.08` para o campo, e `uTime * 0.34` direto na fase da onda. O campo deriva verticalmente em `t * 0.4`.
- O *domain warping*: duas amostras de `fbm` na mesma escala `1.68` (a segunda deslocada por `vec2(3.1, 1.7)`) formam o vetor `warp`, que é recentrado (`warp - 0.5`) e somado ao domínio de uma terceira amostra `fbm`. É isso que curva as faixas em vez de deixá-las retas.
- `bend` = ruído bipolarizado × **4.75** mais `sin(p.x * 1.7 + t) * 0.8`. `wave` = `sin(p.y * 6.5 + bend + uTime * 0.34)`. `ridge` = `pow(max(0, 1 - |wave|), 2.5)` — uma crista fina onde a onda cruza zero.
- O retorno soma um piso **0.1**, o ruído bipolar em ganho **2.0**, a crista em **0.43** e um gradiente horizontal `0.59 * (1.0 - uv.x)` que torna o lado esquerdo da tela sistematicamente mais quente.
- No `main`, o efeito de vidro canelado: **44 canelas** verticais (`uv.x * 44.0`). `lens` é a posição dentro da caneluras no intervalo −0.5…0.5. `jitter` é um deslocamento pseudoaleatório por índice de caneluras, amplitude **0.4** de uma caneluras, para que as colunas não fiquem idênticas. A refração é `(-sin(lens * PI) * 0.9) / 44.0`: máxima no meio-caminho entre o centro e a borda de cada caneluras, nula no centro e nas bordas, e dividida por 44 para ficar em unidades de UV.
- O sulco: `edge = |lens| * 2.0` (0 no centro da caneluras, 1 na borda), `groove = smoothstep(0.6, 1.0, edge)`, escurecendo até **53%**. A emenda: `seam = smoothstep(0.86, 1.0, edge)` somando **0.25** de um branco levemente quente `vec3(1.0, 0.93, 0.9)` — é o brilho de aresta entre duas canelas.
- A cor do campo é atenuada por **0.89** antes das canelas, e no fim leva um grão animado `(hash(gl_FragCoord.xy + uTime) - 0.5) * 0.055`.
- Alfa é sempre 1.0; o fundo é opaco.

### 2.4 A classe `FlutedBackground`

```js
export class FlutedBackground {
	constructor(canvas) {
		this.canvas = canvas;
		this.scene = new Scene();
		this.camera = new OrthographicCamera(-1, 1, 1, -1, 0, 1);
		this.renderer = new WebGLRenderer({ canvas, antialias: true, alpha: false, powerPreference: 'high-performance' });
		this.renderer.outputColorSpace = SRGBColorSpace;
		this.renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, MAX_PIXEL_RATIO));
		this.renderer.setClearColor(0x000000, 1);
		this.geometry = new PlaneGeometry(2, 2);
		this.material = new ShaderMaterial({
			uniforms: {
				uRes: { value: new Vector2(1, 1) }, uTime: { value: 0 },
				ucVoid: { value: new Color() }, ucPlum: { value: new Color() }, ucLav: { value: new Color() }, ucMauve: { value: new Color() }, ucDeep: { value: new Color() }, ucRed: { value: new Color() }, ucHot: { value: new Color() },
			},
			vertexShader,
			fragmentShader,
			depthTest: false,
			depthWrite: false,
		});
		this.quad = new Mesh(this.geometry, this.material);
		this.quad.frustumCulled = false;
		this.scene.add(this.quad);
		this.active = false;
		this.destroyed = false;
		this.animationFrame = null;
		this.lastFrame = 0;
		this.lastRenderTime = 0;
		this.resizeObserver = new ResizeObserver(() => this.resize());
		this.resizeObserver.observe(canvas.parentElement || canvas);
		this.resize();
		this.renderFrame = this.renderFrame.bind(this);
		this.handleVisibilityChange = () => {
			if (document.hidden) this.stopLoop();
			else if (this.active) this.startLoop();
		};
		document.addEventListener('visibilitychange', this.handleVisibilityChange);
	}

	setPalette(palette = {}) {
		const colors = variantPalette({ ...DEFAULT_PALETTE, ...palette });
		this.material.uniforms.ucVoid.value.copy(colors.voidColor);
		this.material.uniforms.ucPlum.value.copy(colors.plum);
		this.material.uniforms.ucLav.value.copy(colors.lavender);
		this.material.uniforms.ucMauve.value.copy(colors.mauve);
		this.material.uniforms.ucDeep.value.copy(colors.deep);
		this.material.uniforms.ucRed.value.copy(colors.red);
		this.material.uniforms.ucHot.value.copy(colors.hot);
	}

	setActive(active) {
		if (this.destroyed || this.active === Boolean(active)) return;
		this.active = Boolean(active);
		if (this.active) { this.resize(); this.startLoop(); } else this.stopLoop();
	}

	startLoop() {
		if (this.destroyed || !this.active || document.hidden || this.animationFrame !== null) return;
		this.lastFrame = performance.now();
		this.lastRenderTime = 0;
		this.animationFrame = requestAnimationFrame(this.renderFrame);
	}

	stopLoop() {
		if (this.animationFrame === null) return;
		cancelAnimationFrame(this.animationFrame);
		this.animationFrame = null;
	}

	resize() {
		if (this.destroyed) return;
		const parent = this.canvas.parentElement || this.canvas;
		const width = Math.max(1, parent.clientWidth);
		const height = Math.max(1, parent.clientHeight);
		this.renderer.setSize(width, height, false);
		this.material.uniforms.uRes.value.set(width * this.renderer.getPixelRatio(), height * this.renderer.getPixelRatio());
	}

	renderFrame(now) {
		this.animationFrame = null;
		if (this.destroyed || !this.active || document.hidden) return;
		this.animationFrame = requestAnimationFrame(this.renderFrame);
		if (now - this.lastRenderTime < TARGET_FRAME_INTERVAL) return;
		const delta = Math.min(0.05, (now - this.lastFrame) / 1000);
		this.lastFrame = now;
		this.lastRenderTime = now;
		this.material.uniforms.uTime.value += delta;
		this.renderer.render(this.scene, this.camera);
	}

	destroy() {
		if (this.destroyed) return;
		this.destroyed = true;
		this.stopLoop();
		document.removeEventListener('visibilitychange', this.handleVisibilityChange);
		this.resizeObserver.disconnect();
		this.geometry.dispose();
		this.material.dispose();
		this.renderer.dispose();
		this.renderer.forceContextLoss?.();
	}
}
```

Razões de cada escolha, para que você não substitua nenhuma:

- `OrthographicCamera(-1, 1, 1, -1, 0, 1)` combinada com `PlaneGeometry(2, 2)` cobre exatamente o clipe −1…1 nos dois eixos. Ainda assim o vertex shader escreve `gl_Position` diretamente, então nem a câmera nem a matriz importam para o resultado — a câmera existe só porque `renderer.render` exige uma.
- `frustumCulled = false` no quad: sem isso, com `gl_Position` escrito à mão, o Three.js pode descartar o mesh por bounding sphere e a tela fica preta.
- `depthTest: false` e `depthWrite: false`: é um fundo, não participa do buffer de profundidade.
- `setPixelRatio` limitado a **1.5**: um shader FBM de tela cheia em telas 3× dobra o custo por nada.
- `setClearColor(0x000000, 1)` e `alpha: false`: o canvas é opaco; a transparência do fundo é feita pelo CSS via `opacity` do contêiner.
- `outputColorSpace = SRGBColorSpace`: as cores dos uniforms são `Color` do Three.js (espaço linear); sem esta linha o fundo sai lavado.
- `uRes` é atualizado em **pixels de dispositivo** (`clientWidth * pixelRatio`), porque o shader lê `gl_FragCoord`, que é em pixels de framebuffer, não em CSS pixels.
- `resize()` mede o **elemento pai** do canvas, e o `ResizeObserver` observa esse mesmo pai. O canvas em si tem `width: 100%; height: 100%` no CSS e não tem dimensão intrínseca própria; medir o canvas geraria realimentação.
- `renderer.setSize(width, height, false)` — o terceiro argumento `false` impede o Three.js de escrever o estilo inline do canvas, o que brigaria com o CSS.
- O throttle: o loop pede `requestAnimationFrame` sempre, mas só renderiza se passaram **1000/30 ms** desde o último desenho. `delta` (usado para avançar `uTime`) é limitado a **0.05 s**, para que uma aba retomada do background não dê um salto na animação.
- `visibilitychange` para o loop quando a aba some e o retoma quando ela volta, mas só se `active` continuar verdadeiro.
- `setActive` sai cedo se o estado não mudou, e chama `resize()` antes de iniciar o loop (o contêiner pode ter mudado de tamanho enquanto estava inativo, com o `ResizeObserver` disparando sobre um elemento de dimensão zero).
- `destroy` é idempotente, remove o listener, desconecta o observer, faz `dispose` de geometria, material e renderer, e chama `forceContextLoss?.()` para liberar o contexto WebGL de imediato.

---

## 3. Integração em `src/pages/index.astro`

### 3.1 Markup

Como **primeiro** filho de `<div id="app">`, antes de qualquer outra coisa:

```html
<div id="detail-background" aria-hidden="true">
	<canvas id="detail-background-canvas"></canvas>
</div>
```

### 3.2 CSS (dentro do `<style>` da página)

```css
#app { --tint: #886644; position: relative; min-height: 100svh; overflow-x: clip; background: #201819; transition: background 1.1s ease; }
#app.mode-detail { background: transparent; }
#detail-background { position: fixed; z-index: 0; inset: 0; overflow: hidden; opacity: 0; pointer-events: none; transition: opacity .8s ease; }
#detail-background canvas { display: block; width: 100%; height: 100%; filter: brightness(.86) saturate(.96) contrast(1.02); }
#app.mode-detail #detail-background { opacity: 1; }
#app.mode-detail::after { position: fixed; z-index: 1; inset: 0; background: radial-gradient(ellipse 58% 70% at 50% 53%, transparent 38%, rgba(5,6,8,.035) 66%, rgba(4,5,7,.16) 100%); content: ''; pointer-events: none; }
```

O fundo é `position: fixed` e cobre a viewport inteira em `z-index: 0`, sob todo o resto. Na tela de coleção ele fica com `opacity: 0`; ao entrar no modo detalhe (`#app.mode-detail`) ele vai a `opacity: 1` com transição de **.8s**, e o `#app` deixa de pintar o próprio `background: #201819` (vira `transparent`) para que o shader apareça. O filtro `brightness(.86) saturate(.96) contrast(1.02)` no canvas é o que impede o gradiente de brigar com o texto por cima: escurece quase 15%, tira um resto de saturação e ganha um pouco de contraste. O pseudo-elemento `::after` do modo detalhe adiciona uma vinheta radial muito sutil por cima do fundo.

`--tint` é uma variável CSS declarada em `#app` com o valor inicial `#886644`. Ela é reescrita em JS e é consumida por outros elementos da página, por exemplo o halo elíptico sob a fita 3D:

```css
#app.mode-detail .stage::before { position: absolute; top: 50%; left: 50%; z-index: 0; width: 82%; height: 61%; border-radius: 50%; background: radial-gradient(ellipse at center, rgba(0,0,0,.18) 0%, rgba(0,0,0,.1) 39%, color-mix(in srgb, var(--tint) 36%, transparent) 57%, transparent 76%); content: ''; filter: blur(52px); opacity: .58; pointer-events: none; transform: translate(-50%, -50%); }
```

### 3.3 JavaScript (dentro do `<script>` da página)

Imports e instanciação, junto dos que já existem:

```js
import { FlutedBackground } from '../scripts/fluted-background.js';
import { extractCoverPalette } from '../scripts/color-palette.js';

const root = document.querySelector('#app');
const detailBackgroundCanvas = document.querySelector('#detail-background-canvas');
const detailBackground = detailBackgroundCanvas ? new FlutedBackground(detailBackgroundCanvas) : null;
const coverPaletteCache = new Map();
```

A função de sincronização:

```js
async function syncCoverPalette(album) {
	if (!album?.cover) return;
	let palette = coverPaletteCache.get(album.cover);
	if (!palette) {
		palette = await extractCoverPalette(album.cover, {
			top: album.accent || album.color || '#ff6b3d',
			bottom: album.color || '#3366ff',
			accent: album.accent || '#f4b45d',
		});
		coverPaletteCache.set(album.cover, palette);
	}
	if (currentAlbum() !== album) return;
	detailBackground?.setPalette(palette);
	root.style.setProperty('--tint', palette.accent);
}
```

Quatro detalhes indispensáveis:

1. **Cache por URL de capa** (`Map` com chave `album.cover`). A extração envolve carregar a imagem e ler pixels; sem cache, cada retorno a um álbum já visto refaz o trabalho. O cache guarda o resultado final, não a promessa.
2. **Fallback derivado do próprio álbum**: cada objeto do catálogo tem os campos `color` (a cor escura da fita) e `accent` (a cor vibrante da etiqueta). Se a extração falhar — capa ausente, erro de rede, canvas contaminado por CORS — a paleta cai para `top: album.accent || album.color || '#ff6b3d'`, `bottom: album.color || '#3366ff'`, `accent: album.accent || '#f4b45d'`. O fundo continua combinando com a fita mesmo sem análise de imagem.
3. **A guarda pós-`await`**: `if (currentAlbum() !== album) return;`. A extração é assíncrona; se o usuário trocar de fita antes de ela terminar, o resultado da fita antiga chegaria depois e sobrescreveria o fundo da nova. A comparação é por **identidade de objeto** com o álbum atualmente selecionado.
4. **`--tint` recebe o `accent` da paleta extraída**, escrito em `root.style` como propriedade customizada inline (que vence a declaração do CSS).

Nos pontos de troca de tela, ao abrir um álbum:

```js
root.classList.add('mode-detail');
detailBackground?.setActive(true);
root.style.setProperty('--tint', currentAlbum()?.color || '#886644');
syncCoverPalette(currentAlbum());
```

Repare na ordem: `--tint` recebe primeiro a cor **imediata** do álbum (`album.color`), síncrona, para que a página não fique com o tint da fita anterior durante a extração; em seguida `syncCoverPalette` a substitui pelo accent extraído quando ficar pronto. `syncCoverPalette` é chamada sem `await` (é fire-and-forget).

Ao fechar o álbum:

```js
detailBackground?.setActive(false);
root.classList.remove('mode-detail');
```

E na liberação de recursos, num listener de `pagehide` que só destrói quando a página realmente está saindo (não em restaurações de bfcache):

```js
window.addEventListener('pagehide', (event) => {
	if (!event.persisted) {
		detailBackground?.destroy();
	}
}, { once: true });
```

## 4. Critérios de aceite

- Abrir uma fita faz o fundo de tela cheia aparecer em 0.8 s com colunas verticais de vidro canelado sobre um campo de calor lentamente ondulante, nas cores daquela capa.
- Trocar de fita muda todas as sete cores da rampa; a estrutura das canelas e das ondas não muda.
- Voltar para a coleção some com o fundo e para o loop de render (nenhum `requestAnimationFrame` ativo).
- Trocar de aba para o fundo e voltar não produz salto na animação.
- Redimensionar a janela reajusta o canvas e o `uRes` sem distorcer a proporção das canelas.
- Uma capa que não carrega não quebra nada: o fundo usa o `color`/`accent` do álbum.

---
`````

Web Audio API

## Prompt 8 — Esfera Solaris Reativa ao Áudio

Visualizador esférico com nuvem de pontos em WebGL usando Web Audio API, deformação por ruído simplex e pulsos solares reativos às batidas de bateria.

1. 

  Prompt WebGL/Audio

#### Esfera Solaris Reativa (solaris-player.js)

  Análise de FFT de frequência e detecção de transientes no áudio, renderizando uma esfera oca animada no display do iPod.

  

  

  Prompt de Código

  

`````
# Prompt 8 — Esfera Solaris reativa ao áudio

Você está continuando a construção do projeto Astro **Spotify 3D** (uma estante 3D de fitas cassete com Three.js). Os prompts 1 a 7 já foram executados: o projeto Astro existe, a dependência `three` (`^0.185.1`) está instalada, o catálogo `src/data/albums.json` existe, a página `src/pages/index.astro` já tem a estante 3D, o roteamento entre coleção e detalhe, o CSS do iPod e o fundo "Fluted Veil" com a paleta extraída da capa. Falta o visualizador de áudio.

Sua tarefa: criar `src/scripts/solaris-player.js`, que desenha na tela do iPod uma **esfera Solaris** — uma nuvem de pontos esférica cuja superfície é deformada por ruído simplex, cujo centro é oco (só o anel tangencial da silhueta aparece), que respira com as bandas de frequência da música e que dispara uma **proeminência solar local** a cada batida detectada de bateria. Todo o processamento de áudio é feito com a Web Audio API sobre o mesmo elemento `Audio` que o player já usa.

---

## 1. Estrutura do arquivo `src/scripts/solaris-player.js`

### 1.1 Imports e constantes

```js
import {
	AdditiveBlending,
	Color,
	Mesh,
	PerspectiveCamera,
	PlaneGeometry,
	Points,
	Scene,
	ShaderMaterial,
	SphereGeometry,
	Vector3,
	WebGLRenderer,
} from 'three';

const DEFAULT_PALETTE = { top: '#ff6b3d', bottom: '#3366ff', accent: '#f4b45d' };
const DEFAULT_CONTROLS = {
	noiseSpeed: 2.35,
	// Slightly farther than the source reference so the complete ring and its
	// beat-driven prominences stay inside the compact player canvas.
	cameraDistance: 13.8,
	beatRadius: 2.67,
	beatFlare: 2.07,
	beatHeat: 1.51,
};
const MAX_PIXEL_RATIO = 1.5;
const TARGET_FRAME_INTERVAL = 1000 / 30;
```

### 1.2 Vertex shader das partículas — transcreva literalmente

```js
const vertexShader = /* glsl */ `
	uniform float uTime;
	uniform float uLow;
	uniform float uMid;
	uniform float uHigh;
	uniform vec3 uBeatTarget;
	uniform float uBeatStrength;
	uniform float uBeatRadius;
	uniform float uBeatFlare;
	uniform float uBeatHeat;
	uniform vec3 uColorTop;
	uniform vec3 uColorBottom;
	uniform vec3 uAccent;
	varying float vAlpha;
	varying float vHeat;
	varying float vCrest;
	varying vec3 vColor;

	vec4 permute(vec4 x) { return mod(((x * 34.0) + 1.0) * x, 289.0); }
	vec4 taylorInvSqrt(vec4 r) { return 1.79284291400159 - 0.85373472095314 * r; }
	float snoise(vec3 v) {
		const vec2 C = vec2(1.0 / 6.0, 1.0 / 3.0);
		const vec4 D = vec4(0.0, 0.5, 1.0, 2.0);
		vec3 i = floor(v + dot(v, C.yyy));
		vec3 x0 = v - i + dot(i, C.xxx);
		vec3 g = step(x0.yzx, x0.xyz);
		vec3 l = 1.0 - g;
		vec3 i1 = min(g.xyz, l.zxy);
		vec3 i2 = max(g.xyz, l.zxy);
		vec3 x1 = x0 - i1 + C.xxx;
		vec3 x2 = x0 - i2 + 2.0 * C.xxx;
		vec3 x3 = x0 - 1.0 + 3.0 * C.xxx;
		i = mod(i, 289.0);
		vec4 p = permute(permute(permute(i.z + vec4(0.0, i1.z, i2.z, 1.0)) + i.y + vec4(0.0, i1.y, i2.y, 1.0)) + i.x + vec4(0.0, i1.x, i2.x, 1.0));
		float n_ = 1.0 / 7.0;
		vec3 ns = n_ * D.wyz - D.xzx;
		vec4 j = p - 49.0 * floor(p * ns.z * ns.z);
		vec4 x_ = floor(j * ns.z);
		vec4 y_ = floor(j - 7.0 * x_);
		vec4 x = x_ * ns.x + ns.yyyy;
		vec4 y = y_ * ns.x + ns.yyyy;
		vec4 h = 1.0 - abs(x) - abs(y);
		vec4 b0 = vec4(x.xy, y.xy);
		vec4 b1 = vec4(x.zw, y.zw);
		vec4 s0 = floor(b0) * 2.0 + 1.0;
		vec4 s1 = floor(b1) * 2.0 + 1.0;
		vec4 sh = -step(h, vec4(0.0));
		vec4 a0 = b0.xzyw + s0.xzyw * sh.xxyy;
		vec4 a1 = b1.xzyw + s1.xzyw * sh.zzww;
		vec3 p0 = vec3(a0.xy, h.x);
		vec3 p1 = vec3(a0.zw, h.y);
		vec3 p2 = vec3(a1.xy, h.z);
		vec3 p3 = vec3(a1.zw, h.w);
		vec4 norm = taylorInvSqrt(vec4(dot(p0, p0), dot(p1, p1), dot(p2, p2), dot(p3, p3)));
		p0 *= norm.x; p1 *= norm.y; p2 *= norm.z; p3 *= norm.w;
		vec4 m = max(0.5 - vec4(dot(x0, x0), dot(x1, x1), dot(x2, x2), dot(x3, x3)), 0.0);
		m *= m;
		return 42.0 * dot(m * m, vec4(dot(p0, x0), dot(p1, x1), dot(p2, x2), dot(p3, x3)));
	}

	void main() {
		vec3 normal = normalize(position);
		// Slow breathing, rolling solar cells and fine filaments give the ring a
		// living surface even between beats. Each layer moves at a different rate
		// so the contour keeps evolving without looking like a rigid rotation.
		float breathing = (sin(uTime * 0.82) * 0.038 + sin(uTime * 0.31) * 0.024) * (1.0 + uLow * 1.5);
		float drift = snoise(position * 0.3 + vec3(-uTime * 0.07, uTime * 0.1, uTime * 0.05));
		float broadWave = snoise(position * 0.56 + vec3(uTime * 0.18, -uTime * 0.11, uTime * 0.07));
		float filament = snoise(position * 1.92 - vec3(uTime * 0.09, uTime * 0.22, -uTime * 0.12));
		float thread = sin(dot(position, vec3(3.7, 5.1, 2.9)) + uTime * 2.4);
		float orbitalWave = sin(atan(normal.y, normal.x) * 7.0 - uTime * 1.1 + normal.z * 4.0);
		float deformation = breathing + drift * (0.09 + uMid * 0.09) + broadWave * (0.19 + uMid * 0.16)
			+ filament * (0.1 + uHigh * 0.12) + thread * (0.024 + uHigh * 0.052)
			+ orbitalWave * (0.032 + uMid * 0.045) + uLow * 0.09;
		vec3 finalPosition = position + normal * deformation;
		vec4 mvPosition = modelViewMatrix * vec4(finalPosition, 1.0);
		vec3 viewNormal = normalize(normalMatrix * normal);
		vec3 viewDirection = normalize(-mvPosition.xyz);
		float fresnel = 1.0 - abs(dot(viewNormal, viewDirection));
		// Only the tangent edge survives. This is what keeps the center entirely
		// hollow and turns the point cloud into the circular Solaris silhouette.
		float rim = smoothstep(0.26, 0.74, fresnel);
		float filamentCrest = smoothstep(0.18 - uHigh * 0.08, 0.82, broadWave * 0.58 + filament * 0.32 + orbitalWave * 0.1);
		// Each detected kick drives one local solar prominence along the rim.
		float beatDistance = distance(finalPosition, uBeatTarget);
		float beatFalloff = 1.0 - smoothstep(0.0, uBeatRadius, beatDistance);
		beatFalloff = pow(beatFalloff, 1.45);
		float flicker = 0.68 + 0.32 * snoise(position * 3.15 + uTime * 4.2);
		float flare = beatFalloff * uBeatStrength * flicker;
		finalPosition += normal * flare * uBeatFlare;
		mvPosition = modelViewMatrix * vec4(finalPosition, 1.0);
		float heat = clamp(filamentCrest * rim * 0.58 + flare * uBeatHeat, 0.0, 1.0);
		float gradient = smoothstep(-2.0, 2.0, position.y + position.x * 0.28);
		vec3 base = mix(uColorBottom, uColorTop, gradient);
		vColor = mix(base, uAccent, clamp(filamentCrest * rim * 0.3, 0.0, 0.3));
		vHeat = heat;
		vCrest = filamentCrest * rim;
		float sparkle = 0.86 + (0.14 + uHigh * 0.18) * sin(dot(position, vec3(8.3, 11.7, 5.9)) + uTime * (4.4 + uHigh * 4.0));
		vAlpha = rim * (0.54 + filamentCrest * 0.54)
			* (0.78 + gradient * 0.22) * sparkle;
		vAlpha += flare * 0.72;
		gl_PointSize = max(1.18, (8.5 / -mvPosition.z) * (1.0 + vCrest * 0.18 + uHigh * 0.36 + flare * 1.55));
		gl_Position = projectionMatrix * mvPosition;
	}
`;
```

Como ler o que este shader faz (não altere nenhum coeficiente):

- `snoise` é o simplex noise 3D canônico de Ashima/Stefan Gustavson, com `permute` e `taylorInvSqrt`. Copie-o inteiro; qualquer troca por um ruído "equivalente" muda toda a superfície.
- **Camadas de deformação**, cada uma numa velocidade e escala diferente e cada uma acoplada a uma banda:
  - `breathing` — duas senoides lentas (0.82 e 0.31 rad/s, amplitudes 0.038 e 0.024) multiplicadas por `(1.0 + uLow * 1.5)`. O grave faz a esfera inteira inflar.
  - `drift` — simplex em escala 0.3, deslocado no tempo por `(-0.07, 0.1, 0.05)`. Peso `0.09 + uMid * 0.09`.
  - `broadWave` — simplex em escala 0.56, tempo `(0.18, -0.11, 0.07)`. Peso `0.19 + uMid * 0.16`. É a camada dominante e também alimenta o `filamentCrest`.
  - `filament` — simplex em escala 1.92, tempo **subtraído** `(0.09, 0.22, -0.12)`. Peso `0.1 + uHigh * 0.12`.
  - `thread` — senoide de alta frequência sobre `dot(position, vec3(3.7, 5.1, 2.9))` com deriva `uTime * 2.4`. Peso `0.024 + uHigh * 0.052`.
  - `orbitalWave` — senoide de 7 lóbulos no ângulo azimutal `atan(normal.y, normal.x)`, girando em `-uTime * 1.1`, mais `normal.z * 4.0`. Peso `0.032 + uMid * 0.045`.
  - Somado a tudo isso, um deslocamento radial constante `uLow * 0.09`.
  - O deslocamento total é aplicado **ao longo da normal** (`position + normal * deformation`), preservando a forma esférica.
- **O fresnel e o anel**: `fresnel = 1 - |dot(viewNormal, viewDirection)|` é ~0 no ponto da esfera voltado para a câmera e ~1 na borda tangencial. `rim = smoothstep(0.26, 0.74, fresnel)` zera o miolo e mantém só a coroa. É essa linha que transforma uma bola de pontos numa **silhueta anelar oca** — sem ela você vê uma esfera cheia, não a Solaris.
- `filamentCrest = smoothstep(0.18 - uHigh * 0.08, 0.82, broadWave * 0.58 + filament * 0.32 + orbitalWave * 0.1)` — as cristas brilhantes. O limiar inferior **desce** com os agudos, o que faz mais crista aparecer nos pratos.
- **Proeminência solar por batida**: `beatDistance` é a distância euclidiana entre a posição já deformada e `uBeatTarget`; `beatFalloff = 1 - smoothstep(0, uBeatRadius, beatDistance)`, elevado a **1.45** para afinar o pico; `flicker = 0.68 + 0.32 * snoise(position * 3.15 + uTime * 4.2)` quebra a bolha perfeita; `flare = beatFalloff * uBeatStrength * flicker`. A posição recebe `normal * flare * uBeatFlare` e **`mvPosition` é recalculada** depois disso — não pule esse segundo `modelViewMatrix * vec4(finalPosition, 1.0)`, senão a proeminência não sai da esfera na tela.
- `heat = clamp(filamentCrest * rim * 0.58 + flare * uBeatHeat, 0, 1)`.
- **Gradiente vertical de cor**: `gradient = smoothstep(-2.0, 2.0, position.y + position.x * 0.28)` — inclinado 0.28 na horizontal, então a transição de `uColorBottom` para `uColorTop` corre em diagonal. `vColor` mistura até 30% de `uAccent` nas cristas.
- `sparkle = 0.86 + (0.14 + uHigh * 0.18) * sin(dot(position, vec3(8.3, 11.7, 5.9)) + uTime * (4.4 + uHigh * 4.0))` — cintilação por ponto, acelerada pelos agudos.
- `vAlpha = rim * (0.54 + filamentCrest * 0.54) * (0.78 + gradient * 0.22) * sparkle` e depois `vAlpha += flare * 0.72`.
- `gl_PointSize = max(1.18, (8.5 / -mvPosition.z) * (1.0 + vCrest * 0.18 + uHigh * 0.36 + flare * 1.55))` — tamanho por perspectiva (`8.5 / -z`), com piso de 1.18 px, inflado pela crista, pelos agudos e fortemente (1.55×) pela proeminência.

### 1.3 Fragment shader das partículas — transcreva literalmente

```js
const fragmentShader = /* glsl */ `
	varying float vAlpha;
	varying float vHeat;
	varying float vCrest;
	varying vec3 vColor;
	void main() {
		vec2 point = gl_PointCoord - vec2(0.5);
		float distanceToCenter = length(point);
		if (distanceToCenter > 0.5) discard;
		float core = smoothstep(0.36, 0.015, distanceToCenter);
		float glow = smoothstep(0.5, 0.09, distanceToCenter);
		vec3 color = mix(vColor, vec3(1.0, 0.97, 0.9), clamp(vHeat * 0.52 + vCrest * 0.18, 0.0, 0.78));
		gl_FragColor = vec4(color, vAlpha * (core * 0.82 + glow * 0.18));
	}
`;
```

Cada ponto é recortado num disco (`discard` além do raio **0.5** em `gl_PointCoord`), com um `core` duro (`smoothstep(0.36, 0.015, d)` — note os limites **invertidos**, é uma rampa decrescente) e um `glow` largo (`smoothstep(0.5, 0.09, d)`), combinados em `core * 0.82 + glow * 0.18`. A cor tende ao branco-quente `vec3(1.0, 0.97, 0.9)` conforme `vHeat * 0.52 + vCrest * 0.18`, saturando em **0.78** para que nem o pico de batida perca completamente a cor da paleta.

### 1.4 O halo — transcreva literalmente

Um único plano de quatro vértices produz a aura ampla. Ele **substitui um pós-processamento de bloom** (`UnrealBloomPass`): num canvas embutido de 142 px de altura, o bloom exigiria múltiplos render targets e passes de blur em cada quadro, que era o principal risco de custo do player. Dois anéis gaussianos desenhados diretamente entregam o mesmo volume luminoso por uma fração do preço.

```js
// A single four-vertex plane produces the broad bloom-like aura. It gives the
// Solaris its luminous volume without the multiple render targets and blur
// passes of UnrealBloom, which were the main risk for the compact player.
const haloVertexShader = /* glsl */ `
	varying vec2 vUv;
	void main() {
		vUv = uv;
		gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
	}
`;

const haloFragmentShader = /* glsl */ `
	uniform float uTime;
	uniform float uLow;
	uniform float uMid;
	uniform float uHigh;
	uniform vec3 uColorTop;
	uniform vec3 uColorBottom;
	uniform vec3 uAccent;
	varying vec2 vUv;
	void main() {
		vec2 point = (vUv - 0.5) * 2.0;
		float radius = length(point);
		float pulse = 1.0 + uLow * 0.055 + uMid * 0.018;
		// The reference's glow lives around the perimeter only. Leaving the
		// center at alpha zero preserves the black hollow of the particle ring.
		float ring = exp(-pow((radius - (0.725 * pulse)) / 0.105, 2.0));
		float outerRing = exp(-pow((radius - (0.79 * pulse)) / 0.19, 2.0));
		float flicker = 0.94 + (0.06 + uHigh * 0.1) * sin(uTime * (4.2 + uHigh * 4.0) + point.y * 3.0);
		vec3 gradient = mix(uColorBottom, uColorTop, smoothstep(-0.75, 0.75, point.y + point.x * 0.2));
		vec3 color = mix(gradient, uAccent, 0.2 + ring * 0.28);
		color = mix(color, vec3(1.0, 0.94, 0.82), ring * 0.18);
		float alpha = (outerRing * (0.075 + uMid * 0.022) + ring * (0.19 + uLow * 0.035))
			* flicker;
		gl_FragColor = vec4(color, alpha);
	}
`;
```

Os dois anéis são gaussianas `exp(-((r - r0)/σ)²)`: o interno em **r0 = 0.725** com σ **0.105** (fino e forte), o externo em **r0 = 0.79** com σ **0.19** (largo e fraco). Ambos os raios são multiplicados pelo `pulse = 1 + uLow * 0.055 + uMid * 0.018`, então o grave expande o halo. O centro fica em alfa zero por construção — é o que preserva o vazio negro no miolo do anel de partículas. O `flicker` oscila 6% (mais nos agudos). A contribuição de alfa é `outerRing * (0.075 + uMid * 0.022) + ring * (0.19 + uLow * 0.035)`, tudo multiplicado pelo flicker.

### 1.5 Construtor

```js
export class SolarisPlayer {
	constructor(canvas) {
		this.canvas = canvas;
		this.controls = { ...DEFAULT_CONTROLS };
		this.scene = new Scene();
		this.camera = new PerspectiveCamera(43, 1, 0.1, 100);
		this.camera.position.z = this.controls.cameraDistance;
		this.renderer = new WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' });
		this.renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, MAX_PIXEL_RATIO));
		this.renderer.setClearColor(0x000000, 0);
		// The reference is a fine, continuous mesh of dots. This is dense enough
		// for its filament-like rim while remaining viable inside the compact player.
		this.geometry = new SphereGeometry(4.2, 160, 360);
		this.material = new ShaderMaterial({
			uniforms: {
				uTime: { value: 0 },
				uLow: { value: 0 },
				uMid: { value: 0 },
				uHigh: { value: 0 },
				uBeatTarget: { value: new Vector3(4.2, 0, 0) },
				uBeatStrength: { value: 0 },
				uBeatRadius: { value: this.controls.beatRadius },
				uBeatFlare: { value: this.controls.beatFlare },
				uBeatHeat: { value: this.controls.beatHeat },
				uColorTop: { value: new Color(DEFAULT_PALETTE.top) },
				uColorBottom: { value: new Color(DEFAULT_PALETTE.bottom) },
				uAccent: { value: new Color(DEFAULT_PALETTE.accent) },
			},
			vertexShader,
			fragmentShader,
			transparent: true,
			blending: AdditiveBlending,
			depthWrite: false,
		});
		this.particles = new Points(this.geometry, this.material);
		this.particles.frustumCulled = false;
		this.haloGeometry = new PlaneGeometry(11.8, 11.8);
		this.haloMaterial = new ShaderMaterial({
			uniforms: {
				uTime: { value: 0 },
				uLow: { value: 0 },
				uMid: { value: 0 },
				uHigh: { value: 0 },
				uColorTop: { value: new Color(DEFAULT_PALETTE.top) },
				uColorBottom: { value: new Color(DEFAULT_PALETTE.bottom) },
				uAccent: { value: new Color(DEFAULT_PALETTE.accent) },
			},
			vertexShader: haloVertexShader,
			fragmentShader: haloFragmentShader,
			transparent: true,
			blending: AdditiveBlending,
			depthWrite: false,
			depthTest: false,
		});
		this.halo = new Mesh(this.haloGeometry, this.haloMaterial);
		this.halo.position.z = -1.18;
		this.scene.add(this.halo);
		this.scene.add(this.particles);
		this.audioContext = null;
		this.analyser = null;
		this.frequencyData = null;
		this.spectrumHistory = null;
		this.spectrumHistoryCount = 0;
		this.spectrumHistoryIndex = 0;
		this.onsetHistory = new Float32Array(43);
		this.onsetHistoryCount = 0;
		this.onsetHistoryIndex = 0;
		this.onsetHistorySum = 0;
		this.onsetHistorySquares = 0;
		this.lastBeatTime = -Infinity;
		this.previousOnset = 0;
		this.beatArmed = false;
		this.quietFrames = 0;
		this.pendingPeak = 0;
		this.pendingPeakTime = 0;
		this.beatIndex = 0;
		this.beatTarget = new Vector3(4.2, 0, 0);
		this.audio = null;
		this.playing = false;
		this.beat = 0;
		this.lowLevel = 0;
		this.midLevel = 0;
		this.highLevel = 0;
		this.active = false;
		this.destroyed = false;
		this.animationFrame = null;
		this.lastRenderTime = 0;
		this.resizeObserver = new ResizeObserver(() => this.resize());
		this.resizeObserver.observe(canvas.parentElement || canvas);
		this.resize();
		this.lastFrame = performance.now();
		this.lastAudioFrame = this.lastFrame;
		this.renderFrame = this.renderFrame.bind(this);
		this.handleVisibilityChange = () => {
			if (document.hidden) this.stopLoop();
			else if (this.active) this.startLoop();
		};
		document.addEventListener('visibilitychange', this.handleVisibilityChange);
	}
```

Decisões que precisam ser mantidas:

- `SphereGeometry(4.2, 160, 360)` renderizada como `Points` — 160 segmentos de largura por 360 de altura, ~58 mil vértices. É a densidade que faz a coroa parecer uma malha contínua de filamentos. Não reduza para "otimizar": a aparência depende dessa contagem.
- `PerspectiveCamera(43, 1, 0.1, 100)` com `position.z = 13.8`. O fov de **43°** e a distância **13.8** foram escolhidos para que o anel completo e as proeminências disparadas pela batida caibam dentro do canvas estreito do player. `aspect` inicial 1 é corrigido no `resize()`.
- `AdditiveBlending` + `transparent: true` + `depthWrite: false` nos dois materiais: pontos sobrepostos somam luz, e nada oculta nada. O halo ainda leva `depthTest: false` e é adicionado à cena **antes** das partículas, ficando em `z = -1.18` atrás delas.
- `alpha: true` e `setClearColor(0x000000, 0)` — o canvas é transparente sobre a tela do iPod.
- `frustumCulled = false` nas partículas, porque o vertex shader desloca vértices para fora da bounding sphere original.
- `uBeatTarget` começa em `(4.2, 0, 0)`, na superfície da esfera.
- **Dois relógios distintos**: `lastFrame` (que governa o `delta` de render) e `lastAudioFrame` (que governa o `delta` da análise de áudio). A análise roda em **todo** quadro do `requestAnimationFrame`, mesmo nos quadros descartados pelo throttle de 30 fps — se ela rodasse só a 30 Hz, transientes de bateria seriam perdidos.

### 1.6 API pública

```js
	attachAudio(audio) { this.audio = audio; }

	prepareAudio() {
		if (!this.audio || this.audioContext) return this.audioContext?.resume() || Promise.resolve();
		const AudioContextClass = window.AudioContext || window.webkitAudioContext;
		if (!AudioContextClass) return Promise.resolve();
		this.audioContext = new AudioContextClass();
		const source = this.audioContext.createMediaElementSource(this.audio);
		this.analyser = this.audioContext.createAnalyser();
		this.analyser.fftSize = 2048;
		// Keep the analyser unsmoothed. A short temporal baseline below handles
		// harmonic rejection without blurring the drum's attack transient.
		this.analyser.smoothingTimeConstant = 0;
		this.frequencyData = new Uint8Array(this.analyser.frequencyBinCount);
		this.spectrumHistory = Array.from({ length: 5 }, () => new Float32Array(this.analyser.frequencyBinCount));
		source.connect(this.analyser);
		this.analyser.connect(this.audioContext.destination);
		return this.audioContext.resume();
	}

	setPlaying(playing) {
		this.playing = playing;
		if (playing) return;
		// A new track must not inherit the old track's transient baseline.
		this.beat = 0;
		this.lowLevel = 0;
		this.midLevel = 0;
		this.highLevel = 0;
		this.previousOnset = 0;
		this.beatArmed = false;
		this.quietFrames = 0;
		this.pendingPeak = 0;
		this.pendingPeakTime = 0;
		this.onsetHistory.fill(0);
		this.onsetHistoryCount = 0;
		this.onsetHistoryIndex = 0;
		this.onsetHistorySum = 0;
		this.onsetHistorySquares = 0;
		this.spectrumHistory?.forEach((frame) => frame.fill(0));
		this.spectrumHistoryCount = 0;
		this.spectrumHistoryIndex = 0;
	}

	startLoop() {
		if (this.destroyed || !this.active || document.hidden || this.animationFrame !== null) return;
		this.lastFrame = performance.now();
		this.lastAudioFrame = this.lastFrame;
		this.lastRenderTime = 0;
		this.animationFrame = requestAnimationFrame(this.renderFrame);
	}

	stopLoop() {
		if (this.animationFrame === null) return;
		cancelAnimationFrame(this.animationFrame);
		this.animationFrame = null;
	}

	setActive(active) {
		if (this.destroyed || this.active === Boolean(active)) return;
		this.active = Boolean(active);
		if (this.active) {
			this.resize();
			this.startLoop();
		} else {
			this.stopLoop();
		}
	}

	setPalette(palette = {}) {
		const next = { ...DEFAULT_PALETTE, ...palette };
		[this.material, this.haloMaterial].forEach((material) => {
			material.uniforms.uColorTop.value.set(next.top);
			material.uniforms.uColorBottom.value.set(next.bottom);
			material.uniforms.uAccent.value.set(next.accent);
		});
	}
```

- `attachAudio(audio)` só guarda a referência ao elemento `Audio` — o **mesmo** elemento que o player usa para tocar, não um segundo.
- `prepareAudio()` cria o `AudioContext` e o grafo **apenas na primeira reprodução**, nunca no construtor. Isso é obrigatório: navegadores bloqueiam `AudioContext` fora de um gesto do usuário (política de autoplay), e um contexto criado cedo demais nasce suspenso. Chamadas subsequentes apenas fazem `resume()`. Cuidado: `createMediaElementSource` só pode ser chamado **uma vez** por elemento; por isso a guarda `if (this.audioContext)`. Depois dessa chamada o áudio deixa de ir direto para os alto-falantes e passa pelo grafo — por isso a cadeia precisa terminar em `analyser.connect(this.audioContext.destination)`, senão a música fica muda.
- `fftSize = 2048` → 1024 bins de frequência.
- `smoothingTimeConstant = 0`: o suavizador embutido do `AnalyserNode` é um filtro exponencial sobre o espectro que **borra justamente o ataque da bateria**, que é o sinal que estamos procurando. A rejeição de harmônicos sustentados é feita adiante, por uma linha de base temporal curta de 5 quadros, que não borra o transiente.
- `spectrumHistory` são **5** `Float32Array` de 1024 posições, usados como buffer circular.
- `setPlaying(false)` zera **todo** o estado de análise. Uma faixa nova não pode herdar a linha de base de transientes da faixa anterior — se herdasse, os primeiros segundos disparariam batidas falsas ou nenhuma.
- `setPalette` escreve as três cores nos **dois** materiais.

### 1.7 `triggerBeat`

```js
	triggerBeat(intensity) {
		this.beatIndex += 1;
		// Golden-angle stepping distributes consecutive flares around the visible
		// tangent edge instead of concentrating every kick in one fixed spot.
		const angle = this.beatIndex * 2.399963229728653;
		this.beatTarget.set(Math.cos(angle) * 4.16, Math.sin(angle) * 4.16, 0);
		// Apply the target immediately, so both the outward flare and its
		// white-hot heat peak land on the same detected kick.
		this.material.uniforms.uBeatTarget.value.copy(this.beatTarget);
		this.beat = Math.max(this.beat, Math.min(1, 0.72 + intensity * 0.28));
	}
```

O passo angular **2.399963229728653** é o ângulo áureo em radianos (`π * (3 − √5)`). Multiplicado por um contador inteiro crescente, ele distribui batidas consecutivas ao redor do anel sem jamais repetir uma posição próxima — sem isso, todo bumbo estouraria no mesmo ponto. O raio **4.16** coloca o alvo pouco abaixo da superfície da esfera (raio 4.2), no plano `z = 0`, que é o plano da coroa visível a partir da câmera. O uniform é escrito **imediatamente**, no mesmo quadro, para que o deslocamento e o pico de calor branco caiam na mesma batida detectada. A intensidade é mapeada em `min(1, 0.72 + intensity * 0.28)`: o piso 0.72 garante que toda batida seja visível, e o `Math.max` com o valor corrente impede que uma batida fraca corte o brilho de uma forte ainda em decaimento.

### 1.8 `readBeat` — a análise de áudio e a detecção de batida

Esta é a parte que não sobrevive a paráfrase. Copie o método inteiro.

```js
	readBeat(now, delta) {
		this.beat = Math.max(0, this.beat - delta * 2.35);
		if (!this.playing || !this.analyser || !this.frequencyData || !this.spectrumHistory) {
			this.lowLevel *= 0.92;
			this.midLevel *= 0.9;
			this.highLevel *= 0.88;
			return;
		}
		this.analyser.getByteFrequencyData(this.frequencyData);
		const binHz = this.audioContext.sampleRate / this.analyser.fftSize;
		const kickEnd = Math.min(this.frequencyData.length, Math.ceil(180 / binHz));
		const snareEnd = Math.min(this.frequencyData.length, Math.ceil(2500 / binHz));
		const cymbalEnd = Math.min(this.frequencyData.length, Math.ceil(10000 / binHz));
		const kickClickStart = Math.min(this.frequencyData.length, Math.floor(1800 / binHz));
		const kickClickEnd = Math.min(this.frequencyData.length, Math.ceil(4500 / binHz));
		const firstBin = Math.max(1, Math.floor(35 / binHz));
		const baselineFrames = this.spectrumHistoryCount;
		const baseline = this.spectrumHistory;
		const writeFrame = baseline[this.spectrumHistoryIndex];
		let kickTransient = 0;
		let snareTransient = 0;
		let cymbalTransient = 0;
		let kickClickTransient = 0;
		let snareMagnitude = 0;
		let cymbalMagnitude = 0;
		let snareLogMagnitude = 0;
		let cymbalLogMagnitude = 0;
		let lowEnergySquared = 0;
		let midEnergySquared = 0;
		let highEnergySquared = 0;
		for (let index = firstBin; index < cymbalEnd; index += 1) {
			const value = this.frequencyData[index] / 255;
			let harmonicBaseline = 0;
			for (let frame = 0; frame < baselineFrames; frame += 1) harmonicBaseline += baseline[frame][index];
			harmonicBaseline /= Math.max(baselineFrames, 1);
			const transient = Math.max(0, value - harmonicBaseline);
			writeFrame[index] = value;
			if (index < kickEnd) {
				kickTransient += transient;
				lowEnergySquared += value * value;
			} else if (index < snareEnd) {
				snareTransient += transient;
				snareMagnitude += value;
				snareLogMagnitude += Math.log(value + 0.0001);
				midEnergySquared += value * value;
			} else {
				cymbalTransient += transient;
				cymbalMagnitude += value;
				cymbalLogMagnitude += Math.log(value + 0.0001);
				highEnergySquared += value * value;
			}
			if (index >= kickClickStart && index < kickClickEnd) kickClickTransient += transient;
		}
		const kickCount = Math.max(kickEnd - firstBin, 1);
		const snareCount = Math.max(snareEnd - kickEnd, 1);
		const cymbalCount = Math.max(cymbalEnd - snareEnd, 1);
		const clickCount = Math.max(kickClickEnd - kickClickStart, 1);
		// These are continuous RMS levels, intentionally separate from the
		// transient detector below. Sustained instruments can now animate the
		// orb without generating false drum flares.
		const lowTarget = Math.min(1, Math.sqrt(lowEnergySquared / kickCount) * 1.95);
		const midTarget = Math.min(1, Math.sqrt(midEnergySquared / snareCount) * 2.05);
		const highTarget = Math.min(1, Math.sqrt(highEnergySquared / cymbalCount) * 2.45);
		const followBand = (current, target, attack, release) => current + (target - current) * (target > current ? attack : release);
		this.lowLevel = followBand(this.lowLevel, lowTarget, 0.26, 0.075);
		this.midLevel = followBand(this.midLevel, midTarget, 0.22, 0.09);
		this.highLevel = followBand(this.highLevel, highTarget, 0.3, 0.12);
		const snareFlatness = Math.exp(snareLogMagnitude / snareCount) / Math.max(snareMagnitude / snareCount, 0.0001);
		const cymbalFlatness = Math.exp(cymbalLogMagnitude / cymbalCount) / Math.max(cymbalMagnitude / cymbalCount, 0.0001);
		// The percussive residual removes steady harmonic components (bass notes,
		// guitar and vocals). Spectral flatness then favours the noise-like snare
		// and cymbal signatures over tonal instrument attacks.
		const kickScore = (kickTransient / kickCount) * (0.6 + Math.min(0.4, (kickClickTransient / clickCount) * 5));
		const snareScore = (snareTransient / snareCount) * snareFlatness;
		const cymbalScore = (cymbalTransient / cymbalCount) * cymbalFlatness;
		const onset = kickScore * 1.35 + snareScore * 0.95 + cymbalScore * 0.22;

		const historyLength = Math.max(this.onsetHistoryCount, 1);
		const mean = this.onsetHistorySum / historyLength;
		const variance = Math.max(0, this.onsetHistorySquares / historyLength - mean * mean);
		const deviation = Math.sqrt(variance);
		const threshold = mean + Math.max(0.008, deviation * 1.2);
		const releaseThreshold = mean + Math.max(0.003, deviation * 0.3);
		if (!this.beatArmed) {
			this.quietFrames = onset < releaseThreshold ? this.quietFrames + 1 : 0;
			if (this.quietFrames >= 3) this.beatArmed = true;
		}
		const isRising = onset > this.previousOnset * 1.04;
		const canTrigger = this.beatArmed && this.onsetHistoryCount >= 7 && now - this.lastBeatTime > 0.12;
		const drumGate = kickScore > 0.009 || snareScore > 0.006 || cymbalScore > 0.008;
		const candidate = canTrigger && drumGate && isRising && onset > threshold;
		if (candidate) {
			this.pendingPeak = Math.max(this.pendingPeak, onset);
			this.pendingPeakTime = now;
		}
		// Peak-picking confirms the end of the attack before firing. This short
		// confirmation window prevents a ripple in one drum hit from becoming two.
		if (this.pendingPeak > 0 && (!candidate || onset < this.pendingPeak * 0.94) && now - this.pendingPeakTime >= 0.016) {
			this.triggerBeat(Math.min(1, (this.pendingPeak - threshold) / Math.max(threshold, 0.06)));
			this.lastBeatTime = now;
			this.beatArmed = false;
			this.quietFrames = 0;
			this.pendingPeak = 0;
			this.pendingPeakTime = 0;
		}
		if (!this.beatArmed && this.pendingPeak > 0 && now - this.pendingPeakTime > 0.18) this.pendingPeak = 0;
		this.previousOnset = onset;
		const replaced = this.onsetHistoryCount === this.onsetHistory.length
			? this.onsetHistory[this.onsetHistoryIndex]
			: 0;
		this.onsetHistorySum += onset - replaced;
		this.onsetHistorySquares += onset * onset - replaced * replaced;
		this.onsetHistory[this.onsetHistoryIndex] = onset;
		this.onsetHistoryIndex = (this.onsetHistoryIndex + 1) % this.onsetHistory.length;
		this.onsetHistoryCount = Math.min(this.onsetHistoryCount + 1, this.onsetHistory.length);
		this.spectrumHistoryIndex = (this.spectrumHistoryIndex + 1) % this.spectrumHistory.length;
		this.spectrumHistoryCount = Math.min(this.spectrumHistoryCount + 1, this.spectrumHistory.length);
	}
```

Guia de leitura do algoritmo, na ordem em que ele acontece:

1. **Decaimento da batida**: `this.beat = Math.max(0, this.beat - delta * 2.35)` no topo do método, todo quadro. Uma batida vai de ~0.72 a zero em cerca de 0.3 s.
2. **Caminho sem áudio** (pausado, ou grafo ainda não criado): as três bandas decaem por fatores fixos **0.92 / 0.90 / 0.88** por quadro e o método retorna. É o que faz a esfera "desinflar" suavemente quando a música para.
3. **Conversão Hz → bin**: `binHz = sampleRate / fftSize`. Com 48 kHz e fft 2048, cada bin vale ~23.44 Hz. Todos os limites são calculados a partir dessa razão, nunca fixados em número de bins:
   - `firstBin` = `max(1, floor(35 / binHz))` — começa em **35 Hz**, pulando o bin DC e o rumor sub-grave.
   - `kickEnd` = `ceil(180 / binHz)` — o bumbo vive até **180 Hz**.
   - `snareEnd` = `ceil(2500 / binHz)` — a caixa até **2500 Hz**.
   - `cymbalEnd` = `ceil(10000 / binHz)` — os pratos até **10000 Hz**; é também o fim de toda a varredura.
   - `kickClickStart` / `kickClickEnd` = `floor(1800 / binHz)` / `ceil(4500 / binHz)` — a faixa do "clique" do batedor no bumbo, entre **1800 e 4500 Hz**. Ela **se sobrepõe** às faixas de caixa e prato de propósito: é acumulada num acumulador separado dentro do mesmo laço.
   - Todos passam por `Math.min(this.frequencyData.length, ...)` para não estourar em taxas de amostragem baixas.
4. **Linha de base espectral**: para cada bin, a média das últimas `spectrumHistoryCount` (até **5**) leituras. O valor corrente menos essa média, com piso em zero, é o **transiente** daquele bin — o resíduo percussivo. Componentes harmônicos estacionários (baixo, guitarra, voz sustentada) já estão na linha de base e desaparecem; só um ataque súbito sobra. O quadro corrente é gravado em `writeFrame` **dentro do mesmo laço**, depois de já ter sido usado o baseline, e o índice circular só avança no fim do método.
5. **Níveis contínuos (RMS)**, deliberadamente separados do detector de transientes: soma dos quadrados por banda, dividida pela contagem de bins da banda, raiz quadrada, multiplicada por **1.95 / 2.05 / 2.45** e limitada a 1. `followBand` é um seguidor com **ataque e liberação assimétricos**: sobe rápido, desce devagar — `(0.26, 0.075)` no grave, `(0.22, 0.09)` no médio, `(0.30, 0.12)` no agudo. Assim instrumentos sustentados animam a esfera sem gerar disparos falsos de bateria.
6. **Achatamento espectral (spectral flatness)**: média geométrica dividida pela média aritmética da banda, `exp(Σ log(v + 0.0001) / n) / max(Σv / n, 0.0001)`. Vale perto de 1 para ruído de banda larga (caixa, prato) e perto de 0 para sinais tonais. Multiplica os escores de caixa e prato, favorecendo assinaturas ruidosas sobre ataques de instrumentos afinados.
7. **Escores por banda**:
   - `kickScore = (kickTransient / kickCount) * (0.6 + min(0.4, (kickClickTransient / clickCount) * 5))` — o transiente grave ponderado pela presença simultânea do clique de 1800–4500 Hz. Um bumbo tem os dois; uma nota de baixo tem só o grave.
   - `snareScore = (snareTransient / snareCount) * snareFlatness`.
   - `cymbalScore = (cymbalTransient / cymbalCount) * cymbalFlatness`.
   - `onset = kickScore * 1.35 + snareScore * 0.95 + cymbalScore * 0.22`.
8. **Limiar adaptativo**: o histórico de onset tem **43 quadros** (cerca de 0.7 s a 60 fps). Média e desvio são mantidos incrementalmente por **soma** e **soma de quadrados** (`variance = E[x²] − E[x]²`, com piso em zero contra erro de ponto flutuante). `threshold = mean + max(0.008, deviation * 1.2)`; `releaseThreshold = mean + max(0.003, deviation * 0.3)`. Os pisos absolutos impedem que o detector fique histérico durante um silêncio.
9. **Rearme (`beatArmed`)**: depois de uma batida, o detector fica desarmado. Ele só rearma após **3 quadros consecutivos** com `onset` abaixo do `releaseThreshold` (`quietFrames`). Qualquer quadro acima zera a contagem. Isso impede que a cauda de um golpe dispare o golpe seguinte.
10. **Critério de candidato**: `candidate = canTrigger && drumGate && isRising && onset > threshold`, onde
    - `canTrigger` = rearmado **e** com ao menos **7** quadros de histórico **e** com mais de **0.12 s** desde a última batida (teto implícito de ~500 BPM);
    - `drumGate` = `kickScore > 0.009 || snareScore > 0.006 || cymbalScore > 0.008` — portas absolutas para não disparar em ruído de fundo;
    - `isRising` = `onset > previousOnset * 1.04` — exige subida de pelo menos 4%.
11. **Pico pendente e peak-picking**: enquanto o candidato se mantém, `pendingPeak` guarda o máximo do onset e `pendingPeakTime` o instante. O disparo só acontece quando o ataque **termina** — ou seja, quando `pendingPeak > 0` **e** (deixou de ser candidato **ou** o onset caiu abaixo de **94%** do pico) **e** passaram ao menos **0.016 s** desde o pico. Essa janela curta de confirmação impede que uma ondulação dentro de um mesmo golpe vire duas batidas.
12. **Intensidade**: `min(1, (pendingPeak - threshold) / max(threshold, 0.06))` — quanto o pico excedeu o limiar, normalizado pelo próprio limiar. Após disparar, tudo é resetado e `beatArmed` volta a `false`.
13. **Expiração do pendente**: `if (!this.beatArmed && this.pendingPeak > 0 && now - this.pendingPeakTime > 0.18) this.pendingPeak = 0;` — um pico que ficou pendurado mais de 0.18 s sem confirmar é descartado.
14. **Atualização circular dos históricos**, sempre no fim: `replaced` é o valor que sai do buffer (zero enquanto ele não encheu), a soma e a soma de quadrados são corrigidas por diferença, o índice avança em módulo e a contagem satura no tamanho. O mesmo vale para `spectrumHistoryIndex` / `spectrumHistoryCount`, com módulo 5.

**Importante: o `now` recebido por `readBeat` está em segundos**, não em milissegundos — todas as comparações temporais acima (0.12, 0.016, 0.18) são em segundos. Veja o `renderFrame` abaixo.

### 1.9 `resize`, `renderFrame` e `destroy`

```js
	resize() {
		if (this.destroyed) return;
		const parent = this.canvas.parentElement || this.canvas;
		const width = Math.max(1, parent.clientWidth);
		const height = Math.max(1, parent.clientHeight);
		this.camera.aspect = width / height;
		this.camera.updateProjectionMatrix();
		this.renderer.setSize(width, height, false);
	}

	renderFrame(now) {
		this.animationFrame = null;
		if (this.destroyed || !this.active || document.hidden) return;
		this.animationFrame = requestAnimationFrame(this.renderFrame);
		const audioDelta = Math.min(0.05, (now - this.lastAudioFrame) / 1000);
		this.lastAudioFrame = now;
		this.readBeat(now / 1000, audioDelta);
		if (now - this.lastRenderTime < TARGET_FRAME_INTERVAL) return;
		const delta = Math.min(0.05, (now - this.lastFrame) / 1000);
		this.lastFrame = now;
		this.lastRenderTime = now;
		const uniforms = this.material.uniforms;
		uniforms.uTime.value += delta * this.controls.noiseSpeed * 0.3;
		uniforms.uLow.value += (this.lowLevel - uniforms.uLow.value) * 0.24;
		uniforms.uMid.value += (this.midLevel - uniforms.uMid.value) * 0.2;
		uniforms.uHigh.value += (this.highLevel - uniforms.uHigh.value) * 0.28;
		uniforms.uBeatStrength.value = this.beat;
		this.haloMaterial.uniforms.uTime.value = uniforms.uTime.value;
		this.haloMaterial.uniforms.uLow.value = uniforms.uLow.value;
		this.haloMaterial.uniforms.uMid.value = uniforms.uMid.value;
		this.haloMaterial.uniforms.uHigh.value = uniforms.uHigh.value;
		this.halo.scale.setScalar(1 + this.beat * 0.085);
		this.renderer.render(this.scene, this.camera);
	}

	destroy() {
		if (this.destroyed) return;
		this.destroyed = true;
		this.stopLoop();
		document.removeEventListener('visibilitychange', this.handleVisibilityChange);
		this.resizeObserver.disconnect();
		this.geometry.dispose();
		this.material.dispose();
		this.haloGeometry.dispose();
		this.haloMaterial.dispose();
		this.audioContext?.close();
		this.renderer.dispose();
		this.renderer.forceContextLoss?.();
	}
}
```

- `readBeat(now / 1000, audioDelta)` acontece **antes** do `return` do throttle: a análise roda em todo quadro do rAF, o desenho só a 30 fps. `now` é convertido para segundos ali.
- `uTime` avança `delta * noiseSpeed * 0.3` (com `noiseSpeed = 2.35`, ~0.705 × o tempo real).
- Os uniforms `uLow`/`uMid`/`uHigh` são uma **segunda** suavização (fatores **0.24 / 0.20 / 0.28**) por cima do seguidor de banda — a primeira acompanha o sinal, a segunda tira o degrau visual entre quadros de render espaçados.
- `uBeatStrength` recebe `this.beat` diretamente (já decaído em `readBeat`).
- Os quatro uniforms compartilhados são **copiados** para o material do halo a cada quadro.
- O halo ainda leva uma escala física `1 + beat * 0.085`, além do `pulse` interno do seu shader.
- `resize` mede o **elemento pai** (o `.solaris-player`), atualiza `camera.aspect` e chama `updateProjectionMatrix()`; `setSize(..., false)` para não sobrescrever o CSS.
- `destroy` fecha também o `AudioContext`.

---

## 2. Contrato com o player em `src/pages/index.astro`

### 2.1 Markup e CSS

Dentro da tela do iPod, entre a linha superior de status e o bloco de identidade da faixa:

```html
<div class="solaris-player">
	<canvas id="solaris-player-canvas" aria-label="Esfera Solaris reativa à música"></canvas>
</div>
```

```css
.solaris-player { position: relative; z-index: 1; height: 142px; margin: 0 -4px -5px; overflow: hidden; }
.solaris-player canvas { display: block; width: 100%; height: 100%; }
```

E, no breakpoint móvel:

```css
@media (max-width: 720px) {
	.solaris-player { height: 164px; }
}
```

O contêiner tem altura fixa de **142 px** (164 px abaixo de 720 px de largura), margens negativas laterais de −4 px e inferior de −5 px para sangrar até as bordas da moldura da tela, e `overflow: hidden`. O canvas preenche 100% × 100% do contêiner — é dele que o `resize()` da classe tira as dimensões, e é ele que o `ResizeObserver` observa.

### 2.2 Ligação em JavaScript

```js
import { SolarisPlayer } from '../scripts/solaris-player.js';

const audio = new Audio();
const solarisCanvas = document.querySelector('#solaris-player-canvas');
const solarisPlayer = solarisCanvas ? new SolarisPlayer(solarisCanvas) : null;
solarisPlayer?.attachAudio(audio);
```

Ao abrir um álbum:

```js
audio.pause();
solarisPlayer?.setPlaying(false);
audio.currentTime = 0;
solarisPlayer?.setActive(true);
```

Ao fechar:

```js
solarisPlayer?.setActive(false);
```

Ao dar play (tanto no botão quanto no carregamento de faixa com autoplay), sempre passando pelo `prepareAudio()` antes do `play()`:

```js
Promise.resolve(solarisPlayer?.prepareAudio()).then(() => audio.play()).then(() => { isPlaying = true; updatePlayer(); }).catch(() => {
	isPlaying = false;
	updatePlayer();
});
```

Nos eventos do próprio elemento de áudio — é daqui que o estado de reprodução chega ao visualizador, e não do clique, para que pausas vindas de qualquer origem sejam capturadas:

```js
audio.addEventListener('play', () => {
	isPlaying = true;
	solarisPlayer?.setPlaying(true);
	updatePlayer();
});
audio.addEventListener('pause', () => {
	isPlaying = false;
	solarisPlayer?.setPlaying(false);
	updatePlayer();
});
```

A paleta vem da mesma função que alimenta o fundo:

```js
detailBackground?.setPalette(palette);
solarisPlayer?.setPalette(palette);
```

E a liberação:

```js
window.addEventListener('pagehide', (event) => {
	if (!event.persisted) {
		solarisPlayer?.destroy();
	}
}, { once: true });
```

## 3. Critérios de aceite

- Com a música parada, a tela do iPod mostra um anel de partículas oco, respirando lentamente, nas cores da capa da fita atual.
- Ao dar play, o áudio continua audível (o grafo termina em `destination`) e o anel passa a reagir: o grave infla a esfera e o halo, os agudos aumentam a cintilação e o tamanho dos pontos.
- Cada golpe de bateria produz **uma** proeminência localizada e branca-quente, em posição diferente a cada batida, decaindo em ~0.3 s. Uma linha de baixo sustentada ou uma voz não devem disparar proeminências.
- Trocar de faixa não deixa resíduo de detecção: os primeiros segundos da faixa nova recalibram do zero.
- Sair do modo detalhe para o loop de render; trocar de aba também.
- Nenhum erro de compilação de shader no console.
- Chamar play duas vezes não recria o `AudioContext` nem lança `InvalidStateError` de `createMediaElementSource`.
`````

Em Breve

# Conteúdo da Aula

O material desta aula estará disponível em breve. Utilize o menu do topo para navegar entre as aulas já publicadas.
