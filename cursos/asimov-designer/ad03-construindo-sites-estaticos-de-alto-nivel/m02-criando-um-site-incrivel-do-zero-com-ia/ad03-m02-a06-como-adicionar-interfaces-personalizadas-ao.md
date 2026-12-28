---
tipo: material
curso: "AI Designer"
disciplina: "Construindo sites estáticos de alto nível com IA"
modulo: "Criando um site incrível do zero com IA"
aula: 6
titulo: "Como adicionar interfaces personalizadas ao WordPress"
duracao: ""
status: material
conteudo_id: 76752
video_id: ""
temas: []
---

# Como adicionar interfaces personalizadas ao WordPress

[AI Designer](../../00-ai-designer.md) › [Construindo sites estáticos de alto nível com IA](../ad03-construindo-sites-estaticos-de-alto-nivel.md) › [Criando um site incrível do zero com IA](ad03-m02-criando-um-site-incrivel-do-zero-com-ia.md)

← [Explorando estratégias alternativas](../m02-criando-um-site-incrivel-do-zero-com-ia/ad03-m02-a05-explorando-estrategias-alternativas.md) · [Preparando o projeto para o Deploy](../m03-como-compartilhar-nosso-site-com-o-mundo/ad03-m03-a01-preparando-o-projeto-para-o-deploy.md) →

Material: <https://drive.google.com/file/d/1WAOm-c6sBIh93LYMLHz-o6oWWJCm3o_R/view?usp=sharing>

## Conteúdo

Ao longo do curso, vimos como utilizar referências visuais e um Design System para orientar a IA na criação de interfaces. Com essa estratégia, é possível gerar desde componentes isolados até páginas completas em HTML, CSS e JavaScript.

Nesta aula, veremos algumas formas de aproveitar esse conteúdo em um site WordPress. Serão apresentadas três abordagens:

- o bloco HTML Personalizado;
- o widget HTML do Elementor;
- o envio dos arquivos com o plugin File Manager.

Cada abordagem atende a um tipo de resultado, permitindo utilizar no WordPress as interfaces criadas com a estratégia apresentada ao longo do curso.

#### 1. Utilizando o bloco HTML Personalizado

A forma mais simples de utilizar o código gerado pela IA é por meio do bloco **HTML Personalizado**, disponível no editor de blocos do WordPress.

No editor da página, clique em **Adicionar bloco**, localize a categoria **Widgets** e selecione **HTML Personalizado**.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/07/local_widget_html.png)

Após inserir o bloco, será exibido um editor contendo três abas: **HTML**, **CSS** e **JavaScript**.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/07/exemplo_widget_card_glass-1024x696.png)

Copie o código gerado pela IA e cole cada trecho na aba correspondente:

- o código **HTML** na aba **HTML**;
- o código **CSS** na aba **CSS**;
- e o código **JavaScript** na aba **JavaScript**.

Depois de inserir os três trechos, clique em **Atualizar** para salvar as alterações. O WordPress renderizará automaticamente a interface utilizando o HTML, aplicará a estilização definida no CSS e executará os comportamentos implementados em JavaScript.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/07/resultado_widget_card_glass-1024x476.png)

> **Observação:** essa abordagem é ideal para componentes isolados, como cards, banners, formulários e pequenas seções.

#### 2. Utilizando o Elementor

Para quem utiliza o **Elementor** como construtor de páginas, também é possível incorporar o código gerado pela IA de forma simples. O editor oferece um widget **HTML**, no qual todo o conteúdo é inserido em um único campo.

No editor do Elementor, pesquise por **HTML** na lista de widgets e arraste o componente **HTML** para a área da página onde deseja inserir a interface gerada pela IA.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/07/elementor_pesquisa.png)

Após adicionar o widget, será exibido um campo para inserção do código.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/07/caixa_edicao_html_elementor.png)

Diferentemente do bloco **HTML Personalizado** do WordPress, em que o HTML, o CSS e o JavaScript são inseridos em abas separadas, no Elementor todo o conteúdo deve ser reunido em um único código. Para isso, organize-o da seguinte forma:

```
<style>
/* CSS */
</style>

<div class="card">
...
</div>

<script>
// JavaScript
</script>
```

```
<style>/* CSS */</style><div class="card">...</div><script>// JavaScript</script>
```

Primeiro, copie o conteúdo da aba **CSS** gerada pela IA e coloque-o entre as tags `<style>`. Em seguida, insira o código **HTML** logo abaixo. Por fim, copie o conteúdo da aba **JavaScript** e coloque-o entre as tags `<script>`.

Depois de colar o código completo no campo do widget HTML, o Elementor interpretará corretamente cada parte do código, renderizando o HTML, aplicando os estilos definidos no CSS e executando os comportamentos implementados em JavaScript.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/07/resultado_elementor_card_glass-1024x528.png)

#### 3. Utilizando o File Manager

A terceira opção é indicada para publicar páginas completas, mantendo juntos todos os arquivos e pastas do projeto. Para isso, utilizaremos o plugin **File Manager**, que permite enviar e organizar esse conteúdo diretamente no servidor pelo painel do WordPress.

Esse plugin permite acessar e gerenciar os arquivos da instalação do WordPress diretamente pelo painel administrativo. Com ele, é possível criar pastas, enviar arquivos e organizar todos os recursos necessários para o funcionamento do site.

Nesta etapa, utilizaremos como exemplo um site baseado no material disponível no curso [Construindo sites estáticos de alto nível com IA](https://hub.asimov.academy/curso/criando-sites-estaticos-com-ia/). O projeto contém os arquivos e as pastas necessários para acompanhar esta parte.

No painel do WordPress, acesse **Plugins > Adicionar plugin**, pesquise por **File Manager**, instale o plugin e faça sua ativação.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/07/pesquisa_plugin_file_manager-1024x635.png)

Abra o **WP File Manager** e localize o diretório raiz da instalação. No exemplo desta aula, ele aparece com o nome `html`.

Clique com o botão direito sobre esse diretório e selecione **New folder**.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/07/nova_pasta_file_manager.png)

Escolha um nome simples para a pasta, evitando espaços, acentos e caracteres especiais. Neste exemplo, utilizaremos o nome `site`.

> Tenha cuidado para não alterar ou excluir os arquivos originais do WordPress, pois isso pode comprometer o funcionamento do site.

Agora, acesse a pasta criada, clique com o botão direito dentro dela e selecione **Upload files**.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/07/upload_files_file_manager.png)

Na janela de envio, estarão disponíveis duas opções:

- **Select Files:** envia arquivos individuais;
- **Select Folder:** envia uma pasta completa com seu conteúdo.

![imagem](https://hub.asimov.academy/wp-content/uploads/2026/07/upload_files_files_e_folder.png)

Envie todos os arquivos e pastas necessários para o funcionamento do site, mantendo a estrutura original gerada pela IA.

O arquivo da página principal deve estar na raiz da pasta criada e receber obrigatoriamente o nome `index.html`. A estrutura pode ficar assim:

```
site/
├── index.html
└── assets/
└── [demais pastas e arquivos necessários]
```

A pasta `assets` pode armazenar os estilos, scripts, imagens, fontes e outros recursos utilizados pelo projeto.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/07/pasta_com_arquivos_file_manager.png)

Também é importante preservar os caminhos utilizados no código. Se o HTML procura um arquivo em `assets/css/style.css`, por exemplo, essa mesma estrutura precisa existir dentro da pasta enviada.

Para visualizar o site, adicione o nome da pasta ao final do endereço do WordPress:

```
https://seudominio.com.br/site/
```

Ao acessar esse endereço, o servidor abrirá o arquivo `index.html` e carregará os demais arquivos do projeto.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/07/site_resultado_file_manager-1024x627.png)

#### Conclusão

Nesta aula, conhecemos três formas de utilizar no WordPress os códigos gerados pela IA.

O bloco **HTML Personalizado** é uma opção simples para inserir componentes e pequenas seções, mantendo o HTML, o CSS e o JavaScript separados. No **Elementor**, os três códigos são reunidos em um único widget, facilitando a inclusão de elementos personalizados em páginas construídas com o editor. Já o **File Manager** permite publicar projetos completos, preservando a estrutura de arquivos e pastas criada pela IA.

A escolha da abordagem depende do tamanho e da organização do projeto. Para componentes isolados, o bloco HTML Personalizado ou o Elementor geralmente são suficientes. Para sites completos, com diferentes recursos e arquivos, o File Manager oferece uma estrutura mais adequada.

---

← [Explorando estratégias alternativas](../m02-criando-um-site-incrivel-do-zero-com-ia/ad03-m02-a05-explorando-estrategias-alternativas.md) · [Preparando o projeto para o Deploy](../m03-como-compartilhar-nosso-site-com-o-mundo/ad03-m03-a01-preparando-o-projeto-para-o-deploy.md) →
