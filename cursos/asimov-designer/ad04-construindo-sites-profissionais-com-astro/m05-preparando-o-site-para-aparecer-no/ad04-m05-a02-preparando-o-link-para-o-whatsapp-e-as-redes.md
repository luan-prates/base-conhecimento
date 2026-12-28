---
tipo: aula
curso: "AI Designer"
disciplina: "Construindo sites profissionais com Astro"
modulo: "Preparando o site para aparecer no Google"
aula: 2
titulo: "Preparando o link para o WhatsApp e as redes sociais"
duracao: "04:58"
status: transcrita
conteudo_id: 78005
video_id: "4dbb1def-c768-42ce-893e-3406477c4ade"
temas: []
---

# Preparando o link para o WhatsApp e as redes sociais

[AI Designer](../../00-ai-designer.md) › [Construindo sites profissionais com Astro](../ad04-construindo-sites-profissionais-com-astro.md) › [Preparando o site para aparecer no Google](ad04-m05-preparando-o-site-para-aparecer-no.md)

← [O cartão de visitas do seu site](../m05-preparando-o-site-para-aparecer-no/ad04-m05-a01-o-cartao-de-visitas-do-seu-site.md) · [SEO também existe dentro da página](../m05-preparando-o-site-para-aparecer-no/ad04-m05-a03-seo-tambem-existe-dentro-da-pagina.md) →

Material: <https://arttools2.com.br/material>

## Transcrição

**[00:00]** Agora que a nossa página já possui título, ícone e descrição, a gente vai cuidar de outra situação que também é muito comum, o compartilhamento de links. Quando alguém envia um link pelo WhatsApp, LinkedIn, Twitter ou qualquer outra rede social, normalmente aparece uma pequena prévia junto com o título e a descrição. E essa prévia não depende apenas das configurações básicas do Google. Para controlar melhor essas informações, a gente usa um conjunto de propriedades chamado Open Graph. O nome parece meio técnico, mas a ideia é bem simples. A gente pode definir o título da prévia, a descrição da prévia e até mesmo a imagem que vai aparecer junto com o link. A imagem merece uma atenção um pouco maior porque ela é justamente o que vai aparecer junto com o link. Então ela tem que ter uma boa qualidade e apresentar o projeto com clareza e funcionar inclusive em tamanhos menores ou maiores.

**[00:47]** Então aqui para mostrar para vocês como que está o nosso link agora. Se eu jogar artus2.com.br, é assim que o nosso site aparece quando a gente envia o link para algum lugar, como por exemplo o WhatsApp. Mas eu vou ensinar para vocês como que a gente deixa isso mais profissional, mais bonito e otimizado. Então o prompt que a gente vai jogar aqui para IA é algo bem simples. A gente vai pedir para atualizar o layout do astro para aceitar a prop opcional como imagem. Se a imagem não for passada, uma imagem por padrão deve ser colocada no lugar. No caso eu vou selecionar essa padrão aqui mesmo da nossa caneta. E a gente vai pedir para adicionar no head todas as metatags do Open Graph, como por exemplo título, descrição, imagem, o tipo que é o website e também cards para o Twitter. Ou seja, quando a gente for publicar o nosso site no Twitter, um link, vai aparecer também uma imagem em formato de card.

**[01:36]** E também vou pedir para lembrar de converter o caminho da imagem em uma URL absoluta, usando astro.site ou astro.url. Porque assim a nossa imagem vai ter uma rota pública e o WhatsApp, o Instagram, o Twitter vai conseguir achar essa imagem para poder colocar como link. Porque a gente tem que lembrar também que a nossa imagem tem que estar em uma rota separada. Porque o WhatsApp, o Twitter, o Instagram, eles não entram no teu site para catar aquela imagem. Então eles precisam do link direto para essa imagem para poder colocar destacado no card na hora que tu enviar o link, por exemplo. Então beleza, vamos jogar e vamos esperar a IA trabalhar. Pronto, a IA já gerou, mas antes da gente ver o resultado tem mais outra coisa que eu quero fazer. Tem mais um prompt que a gente vai jogar para a IA, que vai ser o seguinte. Passe a própria imagem personalizada nas três páginas. Ou seja, cada página vai ter a sua própria imagem, seu próprio título, sua própria descrição.

**[02:22]** Então aqui no index, eu quero uma foto da caneta Art Tools em destaque, na bancada de desenho. E o próximo prompt que a gente vai jogar aqui na IA vai ser o seguinte. Passe a própria imagem personalizada nas três páginas da Art Tools. Ou seja, cada página vai ter a sua própria imagem, seu próprio título, sua própria descrição. Na index.astro, que é a nossa página inicial, eu quero uma foto da caneta em destaque. Então, por exemplo, vamos utilizar essa imagem da caneta preta, que eu acho que é bem impactante para a página inicial. E para a página 2, que é a página de catálogo, eu vou escolher uma outra caneta qualquer. Pode ser essa dourada aqui. E a página 3, que é a nossa página de detalhes da caneta, eu quero que seja a foto específica da caneta que eu esteja compartilhando. Então vai ser a imagem da caneta específica do detalhe. E aqui a gente pode tirar também do selo, edição limitada, pode ser uma foto em detalhe da caneta.

**[03:10]** Vamos dar Enter e eu vou esperar a inteligência artificial trabalhar. Pronto, a IA já atualizou o nosso site e para a gente poder visualizar esses resultados, a gente vai ter que atualizar o nosso código lá no GitHub. E vai ser aqueles três comandos que a gente já utilizou em outras duas aulas aqui. O git é de ponto para garantir que qualquer outro arquivo novo que tenha surgido nesse meio tempo suba junto com o GitHub. git commit menos am e o nome da alteração, que no caso é ajustando links. E por fim, o git push, que é para subir esse conteúdo no teu site. Então a gente vai dar um git push. Pronto, nosso site já está atualizado. E agora também a gente consegue verificar se de fato funcionou os nossos links personalizados pelo WhatsApp, Twitter e etc. E agora se a gente vier aqui no WhatsApp e colar o nosso link aqui, a gente vai ver que já carrega a nossa imagem personalizada, o título e a nossa descrição.

**[03:58]** E quando a gente dá enter, o nosso card fica bonitinho assim. Se a gente baixar essa extensão do Chrome aqui também, Twitter Card Validator, essa extensão aqui, a gente consegue ver também como que vai ficar o nosso site se a gente postar no Twitter o link. Basta abrir essa extensão e automaticamente a gente já consegue ver como que fica o nosso card lá no Twitter. E todas as páginas têm o seu próprio card. Essa aqui era a página da caneta dourada. E se a gente entrar em alguma caneta, por exemplo, essa caneta branca aqui, o card tem que ser da caneta branca. Então, de fato, funcionou os links personalizados com imagem, título e descrição, tanto na nossa página, quanto também para postar no Twitter, WhatsApp e qualquer rede social que seja. Então agora, depois dessa aula, a gente conseguiu fazer o nosso link personalizado com imagem personalizada, título personalizado, descrição personalizada e funciona em qualquer rede social.

**[04:46]** WhatsApp, Twitter, em qualquer lugar que tu postar, vai ter o teu link personalizado. Na próxima aula, a gente vai olhar para o conteúdo que está dentro das suas páginas e vai entender como que o conteúdo que tem dentro delas influencia também no SEO.

---

← [O cartão de visitas do seu site](../m05-preparando-o-site-para-aparecer-no/ad04-m05-a01-o-cartao-de-visitas-do-seu-site.md) · [SEO também existe dentro da página](../m05-preparando-o-site-para-aparecer-no/ad04-m05-a03-seo-tambem-existe-dentro-da-pagina.md) →
