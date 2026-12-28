---
tipo: aula
curso: "AI Designer"
disciplina: "Construindo sites profissionais com Astro"
modulo: "Preparando o site para aparecer no Google"
aula: 3
titulo: "SEO também existe dentro da página"
duracao: "05:36"
status: transcrita
conteudo_id: 78006
video_id: "995b5f65-b48a-4b2e-8663-b31fa02f9ce9"
temas: []
---

# SEO também existe dentro da página

[AI Designer](../../00-ai-designer.md) › [Construindo sites profissionais com Astro](../ad04-construindo-sites-profissionais-com-astro.md) › [Preparando o site para aparecer no Google](ad04-m05-preparando-o-site-para-aparecer-no.md)

← [Preparando o link para o WhatsApp e as redes sociais](../m05-preparando-o-site-para-aparecer-no/ad04-m05-a02-preparando-o-link-para-o-whatsapp-e-as-redes.md) · [Avisando ao Google que o site existe](../m05-preparando-o-site-para-aparecer-no/ad04-m05-a04-avisando-ao-google-que-o-site-existe.md) →

Material: <https://arttools2.com.br/material>

## Transcrição

**[00:00]** Quando a gente comenta sobre SEO, é muito comum a gente imaginar somente título, descrição e o conteúdo que aparece no cabeçalho da tua página. Só que os mecanismos de busca também analisam o que tem dentro da tua página. Nessa aula, a gente vai analisar a estrutura das nossas páginas e garantir que ela está fácil de entender tanto para as pessoas quanto para os mecanismos de busca. O primeiro ponto e o ponto mais crucial é o título da página, que é representado pelo elemento H1. Então, entrando aqui na nossa página, a gente vai encontrar o elemento H1. Vamos ver se tem o elemento H1. E sim, temos o elemento H1 e o nosso título é a caneta mais tecnológica do mundo. Mas será que as outras páginas também tem esse H1? Na página 2, temos também o H1, instrumentos de escrita e precisão. E na página 3, nós temos também um H1 que é personalizado de acordo com o produto.

**[00:49]** Então, o H1 está presente em todas as nossas páginas, mas tem um prompt que eu vou passar para vocês e também vou rodar no meu projeto para garantir que todas as páginas estejam de acordo com esse H1. Algumas regras são, não coloca mais de um H1 na tua página. Isso confunde os algoritmos de busca do Google. Isso porque o H1 representa o conteúdo principal daquela página, enquanto outros elementos como H2, H3 e P ajudam a dividir o conteúdo em partes menores relacionadas. E o prompt que a gente vai jogar vai ser o seguinte, revise a hierarquia dos títulos H1, H2 e H3 nas páginas selecionadas para a caneta ArtTools. Garanta apenas um H1 por página contendo o assunto principal, use H2 para as sessões principais da página, use H3 para sub-itens e cards dentro das sessões e não pule níveis de título e não altere o visual do site.

**[01:40]** Mantenha as classes CSS existentes. Esse prompt serve para verificar se teu site está de acordo e também se não estiver de acordo, ou ele vai te avisar, ou ele vai fazer por conta própria e aí tu revisa. A IA já revisou todas as páginas do nosso projeto, já nos trouxe aqui também a revisão dela e eu vi que ela editou apenas um arquivo, que é a página 2. Então vamos ver aqui o que ela modificou. Ela só trocou que antes era H4, ela colocou para H3 e faz mais sentido de fato. Então vamos aceitar essa alteração. E outra coisa que a gente tem que analisar também é nas imagens. Quando uma imagem transmite alguma informação, ela tem que ter um texto alternativo descrevendo o que tem naquela imagem. Esse texto ajuda as pessoas que utilizam algum tipo de leitura na tela e também oferece mais contexto sobre o conteúdo, então melhora o SEO.

**[02:27]** Então é muito importante que cada arquivo tenha o seu próprio nome referente ao que aquela imagem está transmitindo. E no nosso caso aqui a gente já tem um exemplo claro de como fazer errado, que é por exemplo, pen1. Isso aí não quer dizer nada. Então o correto seria cada modelo ter o seu próprio nome e o nome de cada caneta estar representado ali no nome do arquivo. No meu caso, como é um projeto fictício, eu vou pedir para a própria inteligência artificial colocar um nome nessas canetas. Mas para o teu projeto é muito importante que tu coloque o nome real do que aquela imagem está representando. E por fim a gente tem que revisar o endereço de cada página. Porque, por exemplo, se eu digitar artools2.com.br barra catálogo, é muito mais claro do que, por exemplo, digitar artools2.com.br barra página 2. No nosso caso, se eu digitar barra catálogo, ele deveria abrir essa página que está aqui embaixo.

**[03:16]** Só que se eu clico no Enter, essa página não é encontrada, porque a nossa página de catálogo está denominada página 2. Ou seja, mais um exemplo claro de como fazer os links de forma errada. Pronto, agora a IA já terminou de renomear todas as imagens para um nome que faça mais sentido para aquela imagem. E agora o nosso último comando que a gente vai dar aqui é para ela renomear todas as rotas para serem nomes legíveis e amigáveis. Então, a página inicial não precisa ter nome. A segunda página tem que ser sobre o catálogo. E agora a gente vai rodar o último prompt dessa aula, que é para ela renomear todas as rotas para um nome que faça mais sentido. Então, a primeira rota ela não precisa renomear, pode ser como ela é. A segunda rota ela vai ter que se chamar catálogo, porque é a rota do catálogo. E a terceira, cada caneta vai ter o seu próprio nome.

**[04:02]** Além disso, não dá para esquecer que quando a gente mudar a rota, tem que pedir para a inteligência artificial atualizar automaticamente todas as rotas no cabeçalho e no rodapé. Porque se depois eu clicar em alguma rota do cabeçalho, ela vai ter que redirecionar para a nova rota. Com esse prompt, ela vai fazer tudo isso de forma automática. Então, é só dar Enter. Claro que dependendo do teu projeto, o nome das coisas vão mudar. O importante dessa aula é tu saber que tu vai ter que modificar o nome das imagens para corresponderem de acordo com as tuas imagens. As rotas tem que fazerem sentido para o teu projeto, ou seja, cada página tem que ter a sua própria rota com o seu sentido próprio. Não pode esquecer de colocar o texto alternativo nas imagens e também ter apenas um H1 em cada página. O H1 é o título da página. Pronto, a IA já ajustou para a gente as rotas.

**[04:49]** E se a gente vier aqui e analisar os arquivos, ela alterou também o nome deles, porque o nome dos arquivos é justamente a nossa rota. Então, se a gente vier aqui e navegar pelo nosso site, então se eu clicar aqui, por exemplo, em catálogo, agora a gente vai ver que a nossa rota é barra catálogo. E antes, a nossa rota estava como página 2, e isso estava completamente errado. Então, se a gente clicar aqui em qualquer item da coleção, como por exemplo, Obsidian Matte Black, a gente vai navegar para a página que é do Obsidian Matte Black. Se a gente voltar para o catálogo e clicar, por exemplo, nessa Carbon Fiber Speedliner, a gente vai ver que a nossa rota também é Carbon Fiber Speedliner. Então, agora as nossas rotas também estão de acordo com o SEO que o Google espera. Na próxima aula, a gente vai criar os caminhos para o mecanismo de busca encontrar as nossas páginas. E também a gente vai acompanhar para ver se elas estão devidamente indexadas na internet.

---

← [Preparando o link para o WhatsApp e as redes sociais](../m05-preparando-o-site-para-aparecer-no/ad04-m05-a02-preparando-o-link-para-o-whatsapp-e-as-redes.md) · [Avisando ao Google que o site existe](../m05-preparando-o-site-para-aparecer-no/ad04-m05-a04-avisando-ao-google-que-o-site-existe.md) →
