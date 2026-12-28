---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Continuous Integration"
aula: 5
titulo: "Criando um repositório do Docker Hub"
duracao: "06:52"
status: transcrita
conteudo_id: 11297
video_id: "c6168e97-8b54-46f0-87fa-0e109deb42bb"
temas: []
---

# Criando um repositório do Docker Hub

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Continuous Integration](f336-m23-continuous-integration.md)

← [Criando o workflow de CI - Parte 2](../m23-continuous-integration/f336-m23-a04-criando-o-workflow-de-ci-parte-2.md) · [Publicando a imagem da aplicação no Docker Hub atraves do GitHub Actions](../m23-continuous-integration/f336-m23-a06-publicando-a-imagem-da-aplicacao-no-docker-hub.md) →

## Transcrição

**[00:00]** Olá, pessoal, sejam muito bem-vindos a mais uma aula aqui do nosso curso. E, bom, o nosso próximo passo quanto à construção da nossa pipeline de CI é criar a imagem, fazer o build de uma imagem da nossa aplicação, e então publicarmos essa imagem no repositório de imagens, em um container registry. E, pessoal, a maioria dos grandes provedores de cloud, como a AWS, GCP e Azure, possuem seus próprios container registries. E nós conseguimos publicar as nossas imagens nesses container registries de uma forma muito simples e segura. Geralmente esses serviços são gerenciados, então nós não precisamos nos preocupar com armazenamento e coisas do tipo. Porém, como nós estamos trabalhando aqui num projeto de teste, nós estamos simplesmente aprendendo, eu vou criar um repositório no Docker Hub, porque nós conseguimos criar aqui repositórios públicos no Docker Hub de forma gratuita.

**[00:50]** Nós não precisamos pagar nada por isso, beleza? Porém, nós precisamos ter ciência de que qualquer um consegue visualizar essas imagens, consegue fazer o download dessas imagens, e rodar essas imagens em qualquer lugar, beleza? Na verdade, quando nós criamos uma conta gratuita, nós temos a permissão para criar um repositório privado, porém, somente um. Se nós precisarmos de mais de um repositório privado aqui dentro do Docker Hub, nós precisaríamos de criar uma conta paga, beleza? Então, eu já estou aqui com o site do Docker Hub aberto, acessem hub.docker.com, vocês já verão a tela para criação de usuário, o formulário de criação de usuário aqui. Façam a criação da conta de vocês aí, é bastante simples, bastante direta, não tem segredo. Eu que já possuo uma conta, vou clicar aqui em Sign In, vou informar o meu usuário, beleza?

**[01:40]** E vou informar também a minha senha. E aqui nós temos acesso à tela inicial do Docker Hub, como vocês podem ver aqui, eu não tenho nenhum repositório, se eu clicar aqui em repositórios, vai falar There are no repositories, caso vocês já tivessem, caso eu já tivesse repositórios, eu veria aqui os meus repositórios listados aqui nessa tela, beleza? Bom, então nós vamos lá, a primeira coisa que nós precisamos fazer é criar um repositório, muito simples. E o nome desse repositório, pessoal, será o nome do nosso repositório lá no Docker Hub. Então, deixa eu pegar aqui o nome certinho, só para nós não colocarmos nada errado, beleza? Será FC3 Admin Catálogo de Vídeos, C Sharp. Nós podemos colocar uma descrição aqui, porém eu vou deixar em branco, não é obrigatório.

**[02:28]** Aqui vocês podem ver a visibilidade desse repositório, que está aqui como público, vão manter como público, porém vocês podem observar que nós temos a opção de criar um repositório privado. Então aqui temos uma mensagem dizendo que nós estamos usando zero de um repositório privado. Para obter mais, basta nós clicarmos aqui em Get More, e nós teremos acesso a todos os planos do Docker Hub, beleza? Deem uma olhada caso vocês precisem de criar repositórios privados. Vamos clicar aqui em Create. Beleza, nós já temos agora o nosso repositório. Quando nós fizermos o build da nossa imagem, seja na nossa máquina, seja lá no GitHub Actions, nós podemos fazer o push dessa imagem para esse repositório, certo? E é isso que nós vamos configurar nas próximas aulas. Porém, nós precisamos também aqui de configurar um detalhe, pessoal.

**[03:15]** Aqui na nossa conta, eu vou clicar aqui no meu usuário, vou clicar em Account Settings, vou até a aba Security, aqui do lado esquerdo, no menu esquerdo, e vocês podem ver aqui que nós temos duas sessões, uma sessão para Axis Token e uma sessão para Two-Factor Authentication. Esses Axis Token aqui, pessoal, eles são muito importantes, porque através deles, nós vamos conseguir fazer o login na nossa conta, no nosso repositório aqui de containers, e fazer o push das nossas imagens. O GitHub Actions, para conseguir fazer o push dessas imagens, a publicação dessas imagens, ele precisa de um Axis Token, certo? Inclusive, eu já tenho um Axis Token aqui criado. Eu vou até excluir, vou excluir esse Axis Token, vou clicar aqui em Delete, Delete Forever, beleza?

**[04:00]** Vou clicar aqui em New Axis Token, e vou colocar aqui GitHub Actions Token, porque esse será o Axis Token que nós configuraremos lá no nosso GitHub, certo? As permissões, pessoal, nós podemos dar permissão de leitura, escrita e exclusão, leitura e escrita, somente leitura, e repositório público Read Only, beleza? Nós vamos colocar aqui como Read and Write, que nós só precisamos ler e escrever nesse repositório, certo? Nós vamos clicar aqui em Generate, e muito importante, agora nós precisamos aqui de copiar essa senha. Então, nós não teremos que acessar essa senha novamente, ela só é mostrada para nós nesse exato momento, certo? E nós vamos, poderemos clicar aqui também em Copy and Close, eu vou clicar, e essa senha já está na minha área de transferência.

**[04:50]** Agora eu vou acessar o GitHub, vou acessar o nosso projeto, o nosso repositório, vou até Settings, beleza? Vou descer aqui nas opções do nosso menu lateral, do menu do lado esquerdo, até Secrets and Variables, e vou clicar na opção Actions, e aqui dentro, pessoal, nós conseguimos criar os nossos Secrets. Então, para nós criarmos aqui um Secret, basta nós criarmos em New Repository Secret, onde nós colocamos o nome do nosso Secret e colocamos o valor do Secret, beleza? Porém, eu já havia criado aqui dois Secrets, e nós conseguimos, inclusive, alterar esses Secrets. Nós temos aqui o Docker Hub Token, eu vou clicar aqui em Editar, e vou colar esse novo Secret, que foi o Secret que eu acabei de gerar, uma vez que eu excluí o outro Secret, que era o Secret que estava nessa variável aqui.

**[05:40]** Então, eu vou dar um Update aqui, preciso informar a minha senha, deixa eu informar a senha aqui do meu usuário, beleza, já foi atualizado, vocês podem ver aqui, atualizado agora, e o usuário, pessoal, ele é o nosso usuário aqui no Docker Hub. No meu caso aqui, Gorgomos 96, vocês vão colocar o usuário de vocês. E dessa forma, nós conseguimos acessar esses Secrets lá na nossa Pipeline. Quando nós formos fazer o login no Docker, nós vamos utilizar esses Secrets aqui para realizar essa operação de login, beleza? Então, deixem configurado aí esses Secrets, essas credenciais para vocês. Eu vou voltar aqui e vou excluir, fazer o delete desse Access Token, já que eu estou mostrando esse Access Token.

**[06:28]** A partir do momento que nós excluímos o Access Token, ele se torna inútil. Então, nós não conseguiremos fazer download mais, ou melhor, nós não conseguiremos fazer o login mais utilizando esse Secret, certo? Então, nós já temos aqui agora tudo preparado para nós criarmos o build da nossa aplicação lá na nossa Pipeline. Eu espero que vocês tenham gostado e nós nos vemos na próxima aula.

---

← [Criando o workflow de CI - Parte 2](../m23-continuous-integration/f336-m23-a04-criando-o-workflow-de-ci-parte-2.md) · [Publicando a imagem da aplicação no Docker Hub atraves do GitHub Actions](../m23-continuous-integration/f336-m23-a06-publicando-a-imagem-da-aplicacao-no-docker-hub.md) →
