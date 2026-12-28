---
tipo: aula
curso: "AI Designer"
disciplina: "O Método para Criar Designs Absurdos com IA"
modulo: "Ferramentas essenciais para a formação"
aula: 7
titulo: "A skill img-to-html"
duracao: "04:44"
status: transcrita
conteudo_id: 89096
video_id: "6e3c0dc4-8a22-40c7-a96b-3de045c9fd0b"
temas: []
---

# A skill img-to-html

[AI Designer](../../00-ai-designer.md) › [O Método para Criar Designs Absurdos com IA](../ad02-o-metodo-para-criar-designs-absurdos-com-ia.md) › [Ferramentas essenciais para a formação](ad02-m03-ferramentas-essenciais-para-a-formacao.md)

← [A skill de $1000](../m03-ferramentas-essenciais-para-a-formacao/ad02-m03-a06-a-skill-de-1000.md) · [Teste Final](../m03-ferramentas-essenciais-para-a-formacao/ad02-m03-a08-teste-final.md) →

Material: <https://drive.google.com/file/d/1-u-S5HIllqYXxweUAyLtafJz9EgJciUP/view?usp=sharing>

## Transcrição

**[00:00]** E aí, pessoal, outra ferramenta que eu trouxe para vocês aqui é uma skill minha que ficou até famosa recentemente numa postagem que eu fiz no Instagram e no TikTok, que é essa aqui, do img-to-html. E caso você não tenha visto esse vídeo, eu vou colocar ele aqui para você assistir de novo e entender toda a problemática que a skill resolve e por que eu construí ela e como que usa. Então, aqui vai ele. Eu criei uma skill que resolve um dos maiores problemas de design com inteligência artificial em 2016. E esse é o famoso problema de img-to-code. Só que para que você entenda por que isso aqui é tão importante, você precisa entender antes um outro problema. Hoje, as IAs modernas já são muito boas em design. Tem muita gente já usando elas para criar designs de sites, aplicativos impressionantes. Só que elas têm um grande problema. Elas são viciadas em padrões. Se você usasse uma IA de 2025 e enviasse para ela um prompt pedindo para ela construir um site qualquer, ela te entregaria uma página parecida como essa, abusando de um degradê de roxo com uma estética bem linda.

**[00:54]** E as IAs de agora, é claro, melhoraram, não produzem mais isso aqui. Só que elas continuam tendo os seus padrões. Eles só mudaram um pouco. Um exemplo é o Cloud Opus 5, que é um dos modelos mais avançados do mundo hoje. Adora fazer páginas com fonte serifada em itálico. E o GPT 5.6 lá tem os seus padrões também. E se você não for extremamente específico na hora de pedir alguma coisa para ela, ela sempre cai nesses padrões. A primeira dobra, letra em cima, headline embaixo, três caras. E esse problema normalmente acontece porque você está entrando com o prompt e recebendo diretamente código. E o problema disso é que gerar um design muito fora da caixa, com a IA já tendo que trabalhar a linha HTML, CSS, cuidando de responsividade, se o site está funcionando, é muito difícil, mesmo para os melhores modelos hoje em dia. E o fato dela ter que trabalhar em código logo de cara, engessa a criatividade da IA e trava o resultado do que ela pode fazer.

**[01:41]** Então foi que eu comecei a pensar, cara, qual que é o ambiente que a gente consegue fazer a IA usar 100% da sua criatividade, sem estar se preocupando muito com a funcionalidade da coisa. E a conclusão que eu cheguei é geração de imagem. Porque quando você pede para uma IA gerar uma imagem da interface ou do site que você quer criar, ela consegue te dar ideias muito fora da caixa, muito mais criativas, porque ela não está presa ali à estrutura do HTML. Ela pode explorar a composição, inclinar elementos, realmente criar algo muito mais bonito. Então ao invés da gente utilizar um fluxo de prompt para código, a gente deveria alterar ele para ele ser prompt para imagem para código. Primeiro você prototipa a tela com a imagem para daí ir para código. Só que é claro, aqui tem um grande problema. As IAs ainda são ruins em irem de imagem para código por conta própria. Por exemplo, dá uma olhadinha nisso aqui. Eu entrei no Cloud Code e pedi para o Cloud Opus 5 recriar essa tela aqui em HTML.

**[02:31]** E olha esse resultado aqui. Ele está uma porcaria. E ainda levou quase 20 minutos. Está bem distante da referência original. Os modelos do GPT são melhores hoje em dia, mas eles ainda oscilam. Nesse caso aqui, o GPT 5.6 Sol conseguiu implementar minha tela, só que ele levou meia hora. E nesse outro aqui, ele ficou muito distante. E não é porque os modelos são ruins, mas é porque eles não sabem qual a melhor estratégia para usarem na hora de recriarem uma tela dessas. Então foi por isso que eu passei os últimos 10 dias aqui trabalhando no MySQL que conseguisse guiar qualquer modelo de inteligência artificial para ter muito mais assertividade na hora de replicar uma tela como essa. E aí, cara, depois de testar inúmeros fluxos diferentes, eu cheguei em um que dá certo. E ele funciona mais ou menos assim. Primeira parte deles, eu mando a IA analisar a imagem e gerar um wireframe daquela tela em SVG. Ali ele vai identificar os textos, os componentes que eu vou ter que recriar em HTML de maneira simplificada, mas tendo um esqueleto daquela tela que ele viu.

**[03:19]** E antes de avançar em cada etapa, ele pede a minha revisão. Depois que eu aproveio o wireframe, a gente vai trabalhar por camadas, de baixo para cima. Primeiro, a IA vai reconstruir o background da minha aplicação. Depois vai construir os cards, gerar as imagens com o GPT Image 2 ou o NanoBanana. E aí, por fim, a gente vai focar na tipografia. Com essa skill aqui, eu tenho conseguido fazer modelos muito ruins de design que se tornarem muito melhores por seguir uma estrutura, um passo a passo que funciona para qualquer um. E trabalhar dessa forma aqui vai elevar muito a qualidade de sites, aplicativos que você estiver construindo, sistemas web. Enfim, qualquer coisa no âmbito design com inteligência artificial. Então, o processo da skill é bem parecido com o que já foi no Strike Design System. Vocês vão pedir para a IA de vocês instalar ele. Utilizar ali o //imgtohtml, jogar uma imagem de referência.

**[04:06]** E ela quebra o processo de recriar as imagens passo a passo e vai aprovando com vocês. Ele é bem simples, não tem muito erro. E a demonstração desse cara eu vou fazer em mais detalhes nos projetos que vêm a seguir da trilha. Mas vocês já podem utilizar aí, pedindo para a IA instalar. É bem simples e ela vai explicando, claro, claro, cada etapa que ela vai fazendo. E essa quebra em etapas, passo a passo, é necessário porque eu percebi que é assim. Eu consigo ter muito mais precisão. A IA acerta muito mais detalhes, uma quantidade muito maior de vezes, do que antes, quando eventualmente ela acertava e eventualmente ela errava. Qualquer dúvida que tenha ficado no processo de como instalar, por favor, deixem nos comentários aqui que o time ajuda.

---

← [A skill de $1000](../m03-ferramentas-essenciais-para-a-formacao/ad02-m03-a06-a-skill-de-1000.md) · [Teste Final](../m03-ferramentas-essenciais-para-a-formacao/ad02-m03-a08-teste-final.md) →
