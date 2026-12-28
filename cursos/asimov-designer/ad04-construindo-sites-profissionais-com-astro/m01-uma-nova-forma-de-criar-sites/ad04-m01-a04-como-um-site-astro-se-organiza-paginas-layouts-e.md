---
tipo: aula
curso: "AI Designer"
disciplina: "Construindo sites profissionais com Astro"
modulo: "Uma nova forma de criar sites"
aula: 4
titulo: "Como um site Astro se organiza: páginas, layouts e componentes"
duracao: "04:37"
status: transcrita
conteudo_id: 76967
video_id: "51ada0f2-5fee-41e9-b175-409e90ba7717"
temas: []
---

# Como um site Astro se organiza: páginas, layouts e componentes

[AI Designer](../../00-ai-designer.md) › [Construindo sites profissionais com Astro](../ad04-construindo-sites-profissionais-com-astro.md) › [Uma nova forma de criar sites](ad04-m01-uma-nova-forma-de-criar-sites.md)

← [Preparando seu computador: passo a passo, sem mistério](../m01-uma-nova-forma-de-criar-sites/ad04-m01-a03-preparando-seu-computador-passo-a-passo-sem.md) · [Aproveitando os sites que você já criou](../m01-uma-nova-forma-de-criar-sites/ad04-m01-a05-aproveitando-os-sites-que-voce-ja-criou.md) →

Material: <https://arttools2.com.br/material>

## Transcrição

**[00:00]** Bom, agora que tu já tem o ambiente configurado e capaz de rodar qualquer projeto em Astro, eu quero te mostrar um pouco melhor como que fica a organização de um projeto em Astro antes da gente sair construindo qualquer página com inteligência artificial. Bom, a primeira coisa que tu precisa fazer é baixar o Antigravity, clicar nesse botão Open Folder, achar o projeto que tu acabou de criar, que no nosso caso ali foi o projeto 1, e daí tu consegue ver que o Astro automaticamente já criou alguns arquivos com aquele comando que a gente rodou no terminal. Basta a gente clicar aqui em abrir e a gente já tem aqui os arquivos que ele criou. Bom, então aqui o que a gente consegue ver? A gente tem uma pasta public que é onde fica algumas imagens, dentro dessa pasta src a gente tem alguns assets que vão ser imagens também, a gente tem a pasta components que é muito importante porque vai ser os componentes que a gente vai reutilizar nas outras páginas, a gente tem o layout que também é muito importante, aqui vai ser onde tu vai definir todo o modelo da página.

**[00:55]** Onde vai ficar o cabeçalho, onde vai ficar o rodapé e tu só vai precisar mudar o conteúdo da página. Coisas que aparecem em todas as outras tu não precisa modificar, que é o caso do cabeçalho e do rodapé. E aqui dentro da pasta pages vai ser onde a gente vai ter a nossa página, então aqui como tu consegue ver por exemplo essa página index, o conteúdo dela que é um componente, então aqui tem tudo o que aquela página está exibindo, fora desse componente welcome aqui tem o layout que é a estrutura do site, então esse layout ele funciona como molde, então nesse arquivo layout aqui vai ser onde a gente vai ter todo o modelo do nosso site, o molde dele é aqui que tu vai fazer. Então tudo que se repete em várias páginas como por exemplo o cabeçalho, o rodapé é só colocar dentro do layout, colocar a página dentro do layout que é o que está acontecendo aqui e vai ser esse replicado em todas as páginas que tu utilizar esse layout.

**[01:48]** Então deixa eu rodar aqui pra vocês o projeto, o outro comando que vocês precisam aprender é esse que eu vou jogar no terminal aqui que se chama npm run dev, esse comando começa a rodar o projeto localmente na tua máquina. Então se tu vier aqui no Google Chrome copiar esse link que tem aqui de local host e jogar aqui, tu vai conseguir acessar já o projeto rodando em tempo real na tua máquina. Essa é a cara inicial de um projeto em astro em branco, é assim que ele vai vindo usar. Então eu quero que tu guarde umas coisas bem simples pra te conseguir construir qualquer site utilizando o astro, as páginas elas são como se fossem as rotas do teu site. Ou seja, a gente pode ter uma página inicial, uma página de catálogo, uma página de formulário, todas essas páginas elas vão ficar aqui dentro dessa pasta pages. Cada página representa o endereço aonde o usuário pode acessar.

**[02:35]** Os layouts eles são estruturas compartilhadas em todas as páginas, pensa que o layout ele é a moldura do teu site. Se todas as páginas possuem o mesmo cabeçalho, o mesmo rodapé, essas partes elas podem ficar dentro do layout e tu não precisa ficar replicando em vários arquivos, é só tu colocar aqui e deu. Assim a página vai se preocupar somente no conteúdo específico dela. E componentes são blocos reaproveitáveis, como por exemplo botões, campos pra digitar alguma coisa no formulário por exemplo, cards, formato de alguma imagem. Tudo que pode ser reaproveitado como se fosse um objeto do teu site vai ser um componente. E essa estrutura é muito simples e faz toda a diferença quando o site começa a crescer. E essa organização é o que deixa o site ainda mais fácil de manter ele utilizando inteligência artificial.

**[03:21]** Porque em vez de tu pedir pra inteligência artificial modificar um arquivo inteiro só pra mudar a cor de um botão, tu vai pedir pra ela mudar apenas o componente. E quando ela mudar aquilo, ela vai mudar em todas as páginas automaticamente. O Astro também trabalha com uma outra função muito importante, adicionar interatividade somente aonde precisa. Como eu já disse em outras aulas, o site pode ser carregado somente com textos, imagens e coisas que podem ser extremamente importantes serem carregadas muito rápido. E que não precisam ser carregadas no Javascript imediatamente. Já elementos que precisam de uma interatividade, como por exemplo uma validação num campo de um formulário ou algum botão que faz alguma coisa extremamente específica no site, esses sim vão precisar de algum comportamento e vão precisar rodar o Javascript. No Astro, a página continua leve por padrão e a interatividade é acionada somente nesses pontos que tu disse que precisaria ter interatividade.

**[04:11]** Isso ajuda o site a carregar mais rápido e evita enviar código desnecessário pro navegador. Mas por enquanto eu só quero que tu guarde essas ideias. A página é o destino que o usuário acessa, o layout é a estrutura compartilhada entre as páginas, o componente é um bloco organizado e reaproveitável e a interatividade deve ser adicionada somente aonde precisa. Na próxima aula a gente vai aprender como reaproveitar algum site HTML que a gente já criou e como trazer ele pra essa estrutura do Astro.

---

← [Preparando seu computador: passo a passo, sem mistério](../m01-uma-nova-forma-de-criar-sites/ad04-m01-a03-preparando-seu-computador-passo-a-passo-sem.md) · [Aproveitando os sites que você já criou](../m01-uma-nova-forma-de-criar-sites/ad04-m01-a05-aproveitando-os-sites-que-voce-ja-criou.md) →
