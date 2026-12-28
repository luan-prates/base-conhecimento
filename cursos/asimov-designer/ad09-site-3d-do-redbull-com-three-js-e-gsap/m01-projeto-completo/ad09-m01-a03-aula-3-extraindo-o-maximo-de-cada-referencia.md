---
tipo: aula
curso: "AI Designer"
disciplina: "Site 3D do Redbull com Three.js e GSAP (projeto)"
modulo: "Projeto Completo"
aula: 3
titulo: "Aula 3 – Extraindo o máximo de cada referência"
duracao: "08:10"
status: transcrita
conteudo_id: 79851
video_id: "bf9ea902-e59a-40fb-989d-02c0c4ef9dd5"
temas: []
---

# Aula 3 – Extraindo o máximo de cada referência

[AI Designer](../../00-ai-designer.md) › [Site 3D do Redbull com Three.js e GSAP (projeto)](../ad09-site-3d-do-redbull-com-three-js-e-gsap.md) › [Projeto Completo](ad09-m01-projeto-completo.md)

← [Aula 2 – Encontrando boas referências](../m01-projeto-completo/ad09-m01-a02-aula-2-encontrando-boas-referencias.md) · [Aula 4 – Criando as primeiras animações com GSAP](../m01-projeto-completo/ad09-m01-a04-aula-4-criando-as-primeiras-animacoes-com-gsap.md) →

Material: <https://redbull-3d-asimov.vercel.app/material>

## Transcrição

**[00:00]** Agora chegou a hora de a gente extrair com o máximo de precisão possível o design de uma imagem. A primeira coisa que a gente vai fazer vai ser copiar essa imagem e a gente vai entrar no GPT mesmo. A gente vai jogar essa imagem aqui e uma outra técnica que eu vou sugerir para vocês é extrair o design dessa imagem pedindo para a IA extrair o JSON dela. E o prompt que a gente vai jogar aqui na IA vai ser o seguinte, extraia todos os detalhes dessa imagem e me retorne um JSON, o mais detalhado possível para qualquer IA conseguir replicar isso em formato de código para sites. E a gente vai dar entra. Enquanto a IA vai extraindo o JSON dessa imagem, aqui a gente já ensinou a vocês como extrair o design system de algumas páginas. E extrair o design system é muito bom quando você quer seguir fielmente o design de uma página que já existe. Mas nem sempre você vai ter acesso a essa página ou nem sempre você vai querer copiar idêntico a uma página que a gente já tem.

**[00:50]** Nesse caso a gente achou uma imagem como inspiração. Então a melhor maneira de extrair o máximo poder possível disso aqui é pedindo para extrair o JSON da imagem. Pode mesclar o JSON dessa imagem com o design system de outra página? Pode. Mas para esse projeto a gente vai extrair primeiro somente o JSON dessa imagem para vocês verem como é que funciona. Enquanto a IA vai gerando aqui, a gente vai criar a estrutura inicial do nosso projeto. Se você ainda não assistiu o nosso curso de Astro, eu recomendo que você assista antes de fazer esse projeto. Até para te ter familiarizando com a arquitetura do Astro e entendendo como fazer sites cada vez mais otimizados. Para quem assistiu o curso sabe que criar um projeto em Astro é muito simples. E tu só precisa jogar um comando aqui no terminal para criar os primeiros arquivos. E o comando é npm create astro-latest. É só dar enter e automaticamente já vai criar ali os arquivos iniciais.

**[01:38]** Tu só precisa dizer o nome do teu projeto. E o nome do nosso projeto vai ser redbull-site. Enquanto ele vai criando os nossos arquivos iniciais, vamos ver se a IA já respondeu o nosso JSON. Mas ainda não fez. Então é só esperar um pouco. Agora que a gente já tem os nossos arquivos iniciais, a gente só precisa abrir esse projeto num editor de código. E aqui a gente pode utilizar o antigraft, o cursor, pode usar o indesurf ou qualquer outro editor que tenha IA embutida que tu achar melhor. Nesse projeto aqui eu vou utilizar o cursor, mas realmente tu pode utilizar qualquer editor de código que tu queira desde que tenha IA embutida aqui para te auxiliar. E o modelo de IA que eu vou utilizar vai ser o do próprio cursor aqui mesmo, que é o grok. Mas tu pode também utilizar o modelo de IA que tu queira, seja do cloud, o SONET, o Fable, o do GPT, por exemplo, ou até mesmo a do Gemini. Agora que a IA já extraiu todos os detalhes daquela imagem em formato JSON, a gente vai copiar todo esse JSON.

**[02:29]** A gente vai voltar para o nosso editor de código e colar ali. Junto com o JSON a gente vai colar a nossa referência. E a gente vai digitar um prompt bem simples. Recrie essa primeira dobra seguindo os detalhes do JSON abaixo. Uma outra coisa que eu já quero que ele faça, já que a gente já tem, é o modelo 3D da nossa latinha. Então o que a gente vai fazer? Aqui em Assets a gente vai criar uma nova pasta chamada 3D, só para organização. Se tu não quiser, não precisa, mas eu recomendo. E dentro dessa pasta a gente vai jogar o modelo 3D da latinha que a gente baixou daquele site. E a gente vai anexar esse modelo 3D aqui no prompt. E vai falar para a IA onde ela tem que colocar essa latinha.

**[03:15]** Ao invés de usar a imagem da latinha de Monster centralizada na página, utilize esse modelo 3D no lugar. E pronto, é só esperar a IA trabalhar aqui e ela vai conseguir recriar toda essa primeira dobra sozinha. Pronto, a IA já terminou de trabalhar. Ela fez ali a nossa primeira dobra com base no JSON que a gente forneceu para ela. E agora a gente vai visualizar o que ela fez. É só a gente abrir o terminal e digitar npm run dev. Esse link que ela gerou a gente vai copiar. A gente vai abrir uma nova aba e a gente vai jogar ali. E pronto, esse foi o resultado que ela gerou para a gente. Só que a gente pode ver que a latinha está bem crua. Ela não tem textura, ela não tem o rótulo, ela não tem nada. E também está sobre Monster e a gente quer que seja sobre Red Bull.

**[04:03]** Então a gente vai fazer essas alterações por partes. Primeiro vou pedir para ela alterar os textos Monster para Red Bull. Altere os textos sobre Monster. A página é sobre o Red Bull. E para pegar as texturas é bem simples. A gente só vai voltar aqui nesse site que foi a inspiração nossa. A gente vai procurar por Avif aqui nessa tela lateral. E a gente já tem aqui a textura do alumínio. Isso aqui a gente vai utilizar como textura da latinha. Para o rótulo a gente vai utilizar a inspiração que a gente achou aqui. Que daí a gente encontrou essa foto. Aí a gente pesquisou no Google por essas imagens. E depois a gente achou mais resultados no Pinterest. Eu já tenho todas essas imagens baixadas. Então só vou extrair para o nosso projeto.

**[04:48]** Uma coisa que eu gosto de fazer é criar uma pasta nova para cada coisa. Para não ficar misturado e tornar o código mais fácil de a gente entender. E daí a também entender, dela se achar mais fácil. Então aqui eu vou colocar como texturas. E aí eu vou jogar aqui dentro. A IA também já alterou os textos para Red Bull. E agora eu vou pedir para ela aplicar a textura e os rótulos na latinha. E daí para IA poder colocar a textura para a gente no nosso objeto. É só jogar ali a textura do alumínio no prompt. E falar, aplique a textura de alumínio no nosso modelo 3D. E para aplicar o rótulo, eu vou pegar esse aqui mesmo de Blueberry. Eu vou jogar ali também. E aplique esse rótulo por cima da textura.

**[05:36]** E vamos dar Enter. E pronto, a IA já ajustou ali a textura e o rótulo da latinha. Vamos ver como é que ficou. E era exatamente isso que eu queria. O único erro dela foi que ela colocou de ponta cabeça. Então eu vou pedir isso para ela. O rótulo ficou espelhado verticalmente. Ajuste. Perfeito. A única coisa que ficou faltando aqui foi pedir para a IA alterar o rótulo conforme eu vou clicando aqui nessas setinhas. Que é o que eu vou pedir justamente agora. Troque o rótulo das latinhas conforme eu vou clicando nas setas abaixo. Ao trocar de rótulo, faça a latinha girar mais rápido. Um 5x eu acho que está bom. E agora a gente vai esperar ela trabalhar.

**[06:24]** E o próximo prompt que eu já vou ir detalhando, que eu acho que ela não vai acertar de primeira. Vai ser o seguinte. O background também deve seguir de acordo com a cor mais presente em cada rótulo. O original é o único que deve ser em cinza. E agora eu vou esperar ela trabalhar ali antes de enviar esse prompt. Só para ver se ela vai acertar de primeira. Mas eu acredito que ela não vai fazer essa alteração aqui logo de cara. Perfeito, vamos ver ali o resultado.

**[07:09]** É, eu só não estou vendo a animação. O background até que acertou de primeira, eu achei que não ia acertar. Mas errou a animação de troca. Que é o que eu vou ajustar agora então. Vamos apagar esse prompt. Vamos lá. A animação para trocar o rótulo não funcionou. Não está girando a latinha rapidamente. Perfeito, vamos ver aqui. Só não está rápido. Aí eu mandei o prompt ali. Pronto, vamos ver agora como é que ficou. Tá, é quase isso. Mas eu quero que gire mais rápido. Faz girar ainda mais rápido.

**[07:57]** Vamos ver. Era exatamente isso que eu queria. Então agora está perfeito aqui a nossa primeira dobra. Na próxima aula então a gente vai fazer o que está embaixo dessa dobra aqui e continuar fazendo site.

---

← [Aula 2 – Encontrando boas referências](../m01-projeto-completo/ad09-m01-a02-aula-2-encontrando-boas-referencias.md) · [Aula 4 – Criando as primeiras animações com GSAP](../m01-projeto-completo/ad09-m01-a04-aula-4-criando-as-primeiras-animacoes-com-gsap.md) →
