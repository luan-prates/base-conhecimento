---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - React.js (Front-end)"
modulo: "Videos"
aula: 30
titulo: "Vídeo FileInput 1"
duracao: "09:31"
status: transcrita
conteudo_id: 10322
video_id: "0e212358-561e-48bf-9cd3-950638b2fa7d"
temas: []
---

# Vídeo FileInput 1

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - React.js (Front-end)](../f332-admin-catalogo-de-video-codeflix-react-js.md) › [Videos](f332-m06-videos.md)

← [Vídeo useUniqueCategories hook](../m06-videos/f332-m06-a29-video-useuniquecategories-hook.md) · [Vídeo FileInput 2](../m06-videos/f332-m06-a31-video-fileinput-2.md) →

## Transcrição

**[00:00]** Fala pessoal, como é que vocês estão? Espero que vocês estejam muito bem, eu estou muito bem, seja muito bem-vindo, seja muito bem-vinda a mais uma das nossas aulas. Então, galera, a gente vai dar continuidade aqui ao nosso formulário na parte de vídeos, porque o que está faltando agora é a parte de upload. Então, vamos ver aqui como é que vai ficar? Porque a gente vai vir aqui, por exemplo, criar um novo vídeo e a gente vai começar criando os inputs aqui que vão nos permitir, no final das contas, deixa eu até aumentar aqui a luz, que eles vão nos permitir fazer upload de arquivo, sejam eles arquivos de vídeo, sejam eles arquivos de imagem, a gente vai criar um componente aqui que a gente vai reutilizar ele várias e várias vezes. E como a gente tem, nesse caso aqui, algo que a gente pode reutilizar várias e várias vezes, o ideal é que a gente crie um componente para lidar com essa parte da lógica, até porque a gente vai encapsular dentro desse componente alguns comportamentos que só vão ser interessantes para ele.

**[01:00]** Então, vamos aqui, vem comigo, vamos dar quimiotela e a gente vai começar agora, beleza? Então, olha só, aqui a gente parou no formulário de vídeo, e como eu estava falando para vocês aqui, a gente vai ter alguns inputs para o upload em si do vídeo. E aí, esse input já vai saber discernir quais são os tipos de arquivo que a gente vai estar passando para ele, o que ele vai fazer, principalmente a UI. Então, o ideal é a gente criar um componente genérico que vai representar um input. Mas, Victor, como é que eu faço isso? Primeira coisa, a gente vai ter que utilizar da API do HTML, o input file. Então, a gente vai ter um input file aqui, e esse input file a gente vai estilizar utilizando o Material UI. E aí, não só isso, a gente vai também adicionar alguns comportamentos em cima desse componente.

**[01:50]** Então, bora lá, vamos codar. Primeira coisa que eu vou fazer, como eu quero que seja o componente mais genérico, eu já vou criar ele aqui, e eu vou chamar esse arquivo de input file.tsx. E uma das primeiras coisas que eu vou fazer com ele é já definir como vai ser a minha interface para lidar com esse componente. Eu sempre gosto de começar com a tipagem, porque ela ajuda a gente a pensar na forma que a gente vai estruturar o componente. Então, eu vou fazer o seguinte, eu vou ter um type props. E aqui, inicialmente, eu vou criar um onChange.

**[02:35]** O compilant é ótimo, porque ele já pega aqui do nome e ele já me ajuda. Então, pronto, aqui a gente vai ter um onChange, ou seja, a gente vai receber esse callback, e nesse onChange aqui, a gente vai ter um file, e ele vai retornar a função void. Belezinha. Com isso, eu vou criar aqui o componente, o nosso componente de... Vou criar o nosso componente em si, e aí a gente vai fazer o nosso export. Eu não gosto de fazer export default, ele dificulta bastante a gente na hora de debugar, de melhorar a aplicação.

**[03:20]** Então, o que eu vou fazer, na verdade, aqui, eu vou utilizar o react como props ali, e a gente vai ter o nosso input file. Então, vamos aqui, input file, ele vai ser do nosso tipo props, então a gente vai ter aqui type props. Eu poderia também adicionar uma interface aqui, não teria problema nenhum, no caso aqui, quando você está definindo dentro dessa forma do componente, que é a única coisa que eu tenho que fazer, é simplesmente remover, mas no nosso caso, a gente não vai se preocupar muito com isso agora. Então, dito isso, agora a gente vai vir aqui, e nós vamos ter o nosso componente. Não só isso, eu vou exportar esse componente. Vou dar um export nesse input file, aliás, eu vou já colocar ele aqui, e aí a gente já pode começar pensando o que a gente vai fazer aqui.

**[04:15]** No caso, a gente vai ter aqui o nosso componente em si, onde a gente vai ter alguns handles, e a gente vai ter também o nosso input com o TextField. Então, vamos começar com isso, a gente vai fazer aqui um return, dentro desse return, a gente vai ter o nosso primeiro input. O input em si, vamos analisar como é que ele vai ficar, então eu vou abrir e fechar aqui, só para o Javascript não reclamar, o TypeScript não ficar reclamando. A gente vai ter aqui o nosso input, o nosso input, a gente tem alguns props que a gente tem que passar, o tipo, a gente pode especificar que o tipo é file, tem vários tipos diferentes aqui em type, a gente tem o nosso ID, a gente pode passar um ID caso fosse ajudar em testes ou algo do tipo.

**[05:09]** Eu gosto sempre de colocar, mas isso aqui fica um pouco mais opcional, porque a gente pode ou não utilizar ele no futuro. A gente vai ter aqui o style, o nosso style aqui, no caso eu quero que o meu input não seja visível, e aí eu vou já explicar o porquê. Na verdade, ele vai simplesmente servir ali para enquanto eu estiver clicando no input em si, mas eu vou ter um UI que vai estar por cima dele. Então, esse input é simplesmente para guardar ali a referência do nosso arquivo, e guarda muito bem essa parte da referência, beleza? Então, aqui a gente tem o nosso input, ele é tipo file, a gente pode dizer também um accept, e aí ele já vai nos dizer quais são. Se eu vou só aceitar imagens, vou aceitar, por enquanto, asterisco aqui seria todo mundo no caso, então por enquanto é isso, esse vai ser o nosso input.

**[06:06]** E aí, agora, a gente podia vir aqui, deixa eu só copiar e colar aqui, continue, e a gente pode adicionar aqui o nosso onChange, e aí a gente vai ter um evento de onChange, e aí eu gosto sempre de criar ele aqui em cima, então a gente vai ter aqui um const handler change, e ele vai ser do tipo onChange, por enquanto ele não vai fazer nada, e eu vou simplesmente dizer que o onChange desse input vai ser nosso handleChange. Perfeito, simples, clean, fácil, fácil, fácil, e o que a gente vai fazer agora é adicionar aqui o nosso TextField aqui por cima. Então, vamos fazer isso agora, vou ter aqui um TextField, e aí esse TextField, a gente vai colocar alguns props nele, então vou abrir e fechar ele aqui, primeira coisa é que eu quero que nesse TextField eu vou dizer que o type é text, e aí, logo na sequência, a gente vai dizer que eu vou ter um placeholder, select file, gostei desse placeholder, e eu quero também colocar um botão no final desse TextField, e aí a API do Material UI deixa a gente fazer o input props, dentro desse input props, a gente vai ter aqui readOnly, importantíssimo que seja true, e aí a gente vai passar aqui um endAdornment, e aqui a gente vai ter simplesmente um label, vou colocar aqui label, e fechou, agora a gente importa o botão do Material UI,

**[07:58]** e aí a gente já tem aqui um componente minimamente feito, e aí, o que eu vou fazer agora, eu vou aqui no meu formulário de create, só para fins aqui ilustrativos, a gente vai começar, eu vou ter aqui um próximo form input, form control, eu vou trazer o meu input file, beleza, a gente vai até fechar aqui, e eu vou criar um form label aqui já, vou chamar de img, e aqui o nosso input file, ele especifica que a gente precisa ter um change, no caso eu vou simplesmente dar um console.log aqui, sem compromisso nenhum com a realidade, e é isso, vamos ver o que aconteceu, olha só que coisa maravilhosa, a gente já tem aqui o nosso botão de input, que por enquanto não está fazendo muita coisa, mas na próxima aula, a gente vai ver exatamente como acionar a API nativa do browser, para fazer seleção de arquivo baseado nesse input, beleza.

**[09:08]** Então é isso galera, eu espero que você tenha gostado dessa aula, se ficou alguma dúvida, não deixe de mandar sua dúvida, porque sua dúvida é muito importante para todos nós, então manda lá, porque só assim a gente vai saber exatamente como poder te ajudar, me segue em todas as redes sociais, é vitorm, alencai, todas elas, vai lá, manda sua pergunta, eu vou ficar mega feliz de responder, beleza, eu vou ficando por aqui, e eu vejo você na próxima, até mais.

---

← [Vídeo useUniqueCategories hook](../m06-videos/f332-m06-a29-video-useuniquecategories-hook.md) · [Vídeo FileInput 2](../m06-videos/f332-m06-a31-video-fileinput-2.md) →
