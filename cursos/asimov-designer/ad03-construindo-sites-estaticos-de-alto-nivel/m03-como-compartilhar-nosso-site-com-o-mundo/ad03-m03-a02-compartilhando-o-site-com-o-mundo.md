---
tipo: aula
curso: "AI Designer"
disciplina: "Construindo sites estáticos de alto nível com IA"
modulo: "Como compartilhar nosso site com o mundo?"
aula: 2
titulo: "Compartilhando o site com o mundo"
duracao: "05:29"
status: transcrita
conteudo_id: 71458
video_id: "14f99c36-42cc-4840-a778-acaafdc5d108"
temas: []
---

# Compartilhando o site com o mundo

[AI Designer](../../00-ai-designer.md) › [Construindo sites estáticos de alto nível com IA](../ad03-construindo-sites-estaticos-de-alto-nivel.md) › [Como compartilhar nosso site com o mundo?](ad03-m03-como-compartilhar-nosso-site-com-o-mundo.md)

← [Preparando o projeto para o Deploy](../m03-como-compartilhar-nosso-site-com-o-mundo/ad03-m03-a01-preparando-o-projeto-para-o-deploy.md) · [Criando um domínio personalizado (e como atualizá-lo)](../m03-como-compartilhar-nosso-site-com-o-mundo/ad03-m03-a03-criando-um-dominio-personalizado-e-como-atualiza.md) →

Material: <https://drive.google.com/file/d/1WAOm-c6sBIh93LYMLHz-o6oWWJCm3o_R/view?usp=sharing>

## Transcrição

**[00:00]** E perfeito, agora é a hora de a gente colocar o nosso site no mundo, disponível para qualquer um através de uma URL pública. E a gente já deixou ele organizadinho aqui desde a última aula, com uma estrutura bem certinha e funcional, e a gente também trabalhou nesse comite para levar ele, para deixar no último estado. Vamos primeiro colocar isso aqui no GitHub, porque o processo, recapitulando, vai ser o seguinte. A gente leva isso aqui para o GitHub, depois cria um projeto no Vercel e faz a Vercel se comunicar com o GitHub. E o mais legal é que a Vercel vai ficar automaticamente esperando por qualquer atualização que a gente fizer na branch principal, na main. Então, se a gente decidir mudar o site aqui e fizer alguma autorização e levar a main para um outro estado, ao jogar o nosso Git local para o GitHub, automaticamente o nosso site vai ser autorizado, porque ele vai detectar que houve uma atualização nessa branch da main.

**[00:50]** Essa vai ser a lógica dele. Então, o que a gente tem que fazer em primeiro lugar? Eu vou vir aqui no GitHub, e a gente vai clicar aqui em cima em Create New, New Repository. A gente vai criar o nosso próprio repositório. E aqui eu vou colocar o nome Rtools Website. É o site da nossa caneta. Não vou colocar nenhuma descrição, não vou colocar mais nada, podem deixar do jeito que está, ou se quiserem dar uma pequena descrição aqui, mas tanto faz. Vamos clicar em Criar esse repositório aqui. E é isso. Isso aqui é um repositório vazio, por enquanto não tem nada. Ele tem algumas instruções que a gente pode fazer aqui sobre ou criar um novo repositório através da linha de comando, que são os mesmos comandos que a gente estava utilizando antes, ou isso aqui, jogar ou push, empurrar um repositório existente da linha de comando para cá. E é isso que a gente vai fazer.

**[01:35]** E olha que simples, a gente copia, vem para cá, e eu vou até explicar o que são esses comandos aqui, vou fazer um de cada um. Primeiro, a gente vem no Git, no nosso repositório, e está dizendo que eu quero conectar ele remotamente com uma origem que está nesse P aqui. E o que esse comando está dizendo aqui? A gente está conectando o nosso Git local remotamente e eu estou adicionando esse origin, que é o apelido que o Git usa para se referenciar aqui a branch, ou essa versão que o GitHub está acompanhando. Isso aqui, de novo, galera, se tiverem dificuldades, não estiverem entendendo os conceitos, a gente tem um curso letivo inteiro aqui sobre GitHub, mas de maneira geral, de maneira simplificada, o que eu estou tentando trazer para vocês aqui é só a intuição da coisa, o que está acontecendo. Então, eu vou colocar esse nosso código aqui.

**[02:20]** Ele deu, ele já deu git remote add origin, conectei aqui a minha pasta com esse projeto na nuvem aqui. Agora, eu vou dar um git branch main, no caso, a gente já tem aqui a main, nem era necessário isso aqui. E aí, por fim, a gente vai usar o comando git push traço o origin main. Então, eu vou linkar essa minha main aqui ao origin, que é onde o GitHub está. E agora, ele está fazendo esse nosso upload aqui do arquivo. Se eu vim aqui e atualizar, reparem que a gente tem agora main barra origin, ou seja, o GitHub está aqui nesse mesmo checkpoint aqui e a nossa main, que é a branch principal, também. Se vocês voltarem aqui no GitHub e atualizarem, vocês vão ver agora uma página diferente com todos os nossos arquivos aqui dentro. Index, os nossos assets, tudo isso aqui está compartilhado com o mundo.

**[03:10]** Outras pessoas poderiam acessar e ver nosso site, vocês conseguem entrar e pesquisar por esse link aqui, porque eu montei um repositório público. Esse site aqui é público, mas vocês poderiam ter colocado privado também, sem problema nenhum. E a vantagem do GitHub é uma espécie de backup que a gente consegue fazer dos nossos projetos. Então, imaginem que meu computador aqui, de repente, tem algum problema. Esse site aqui já está garantido que eu não vou perdê-lo, porque ele está no GitHub também. E a Vercel vai ler diretamente daqui. Próximo passo, a gente vem agora na Vercel. Vamos clicar em sign up. Eu acho que eu não tenho conta aqui. Vamos colocar por enquanto que estou trabalhando em um projeto pessoal aqui. Vamos colocar o ArtTools Websites. Esse aqui é o nosso projeto. E eu vou criar a minha conta aqui. Eu vou conectar com o GitHub, porque ele já vai fazer essa conexão direta com o que a gente precisa. Vou botar um Authorize Vercel. Ah, eu já criei uma conta do Vercel, então vou ter que clicar em Logar.

**[03:57]** Vou logar, mas vocês clicariam ali em sign up, criariam essa conta e ele deixaria. Perfeito. Depois de fazer o login, vocês vão chegar em uma página como essa. E agora a gente vai clicar aqui em cima, nesse triângulo, e voltar para esse grande dashboard dele aqui. E a gente vai clicar aqui em Add New Project. Aqui nessa tela, a gente vai importar os meus GitHub repositórios. Eu vou clicar aqui em Continue with GitHub. Ele vai pedir uma autorização do GitHub para poder ver os projetos pela Vercel aqui. A conexão está completa. Ele está pedindo, no meu caso, que eu instale uma aplicação no meu GitHub para poder visualizar tudo isso. Eu vou clicar em Instalar. Vou instalar no meu repositório pessoal, caso vocês tenham mais um, em todos os repositórios. E a instalação para mim foi completa. E aqui a gente vai clicar no ArtTools Website e vou clicar em Import. Chegando nessa tela, a gente está quase pronto para ter o nosso site publicado.

**[04:44]** Eu vou deixar esse nome aqui mesmo. Vou deixar isso aqui dessa forma. E aqui, por se tratar de um site estático e simples, também não precisa colocar nada aqui. É tudo bem fácil. A gente vai clicar em Deploy. Esse processo pode levar um tempinho. E aí, está pronto. A gente já tem aqui o nosso site publicado. Vamos ver? Vou clicar em Continue aqui. E aí, meu site está aqui. arttools-website.vercel.web Reparem que ele está exatamente da mesma forma que a gente tinha desenvolvido aí. Só que a vantagem é que, se vocês compartilharem um nome que foi gerado para vocês aí com outras pessoas, qualquer pessoa consegue acessar isso aqui. E aí, para fechar, galera, na última aula, eu vou ensinar vocês a como atualizar coisas aqui, qual o processo que a gente tem que fazer para poder atualizar e como que a gente faz para trocar esse nome por um nome próprio, por algum site que a gente queira, de fato, usar.

---

← [Preparando o projeto para o Deploy](../m03-como-compartilhar-nosso-site-com-o-mundo/ad03-m03-a01-preparando-o-projeto-para-o-deploy.md) · [Criando um domínio personalizado (e como atualizá-lo)](../m03-como-compartilhar-nosso-site-com-o-mundo/ad03-m03-a03-criando-um-dominio-personalizado-e-como-atualiza.md) →
