---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Entidade"
aula: 7
titulo: "Dicas de extensões do VSCode para rodar os testes"
duracao: "04:45"
status: transcrita
conteudo_id: 11481
video_id: "2a118178-5b1e-4a2d-9933-d4cbf87d2a76"
temas: []
---

# Dicas de extensões do VSCode para rodar os testes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Entidade](f344-m04-categoria-entidade.md)

← [Testando outras operações de Categoria](../m04-categoria-entidade/f344-m04-a06-testando-outras-operacoes-de-categoria.md) · [Sobre objetos de valores](../m04-categoria-entidade/f344-m04-a08-sobre-objetos-de-valores.md) →

## Transcrição

**[00:00]** Saudades, beleza? Continuamos essa saga aqui no nosso Admin do catálogo. Nessa aula eu quero mostrar outras opções para que vocês possam rodar os testes, inclusive eu até uso essas opções eventualmente, tá, com o JSLi ou o VS Code. Tem duas extensões que você pode ficar clicando para poder rodar esses testes, etc. Ultimamente eu tenho rodado com aquele modo Watch, ele tem sido muito mais produtivo para mim. Então eu deixo o modo Watch ali, vou mudando os testes, faço a verificação embaixo, mas às vezes você não quer, por qualquer motivo, tá com preguiça. Então tem as extensões que nós vamos ver aqui na aula, tá? Eu vou digitar aqui, JET, são essas duas extensões aqui, eu posso até acrescentá-las, pega aqui o ID dela, na verdade eu posso até copiar o ID por aqui também, ó, copy extension ID. Lembra daquele customizations que a gente colocou?

**[01:01]** Então eu posso pegar aqui o ID, ó. Essa extensão é feita pelo próprio time que mantém o Jest, e o JestRunner, esse aqui vai mostrar uma arvorezinha dos testes, é bem legal também. E o JestRunner, ele é mais simples, mas também é mais fácil para poder fazer, você clica ali direto e já faz, apesar que o Octa também, você tem a árvore, você clica lá, mas o JestRunner, você vê esse run ali dentro do próprio arquivo do teste. Então vamos copiar aqui também essa extensão, eu vou jogar, aí vocês escolhem, tanto faz, né, a forma que vai ser feito, eu não quero reiniciar aqui o meu DevContainer, deixa ele instalar os dois, ó. Então agora, dentro do meu arquivo de teste, a gente vai ter o run, então eu posso chegar aqui e executar somente um cara, isso aqui é bem legal, né, torna-se produtivo. Deixa eu fechar esses terminais aqui, vamos rodar. O que é que ele está cheando aqui comigo, que... agora foi. Então, dessa forma eu posso executar somente um teste e desconsiderar os outros. Então, tem como a gente fazer esse skipped aqui, mas tem que ficar digitando alguns comandos, é que é bem rápido, né.

**[02:30]** E o Opta, ele cria aqui uma parte de teste, então ele identifica a aplicação, a pasta, e tem aqui o teste, ele identifica tudo pra gente, aqui também é muito bacana, porque a gente sabe todos os testes que tem, eu posso rodar. O que você deve tomar cuidado, às vezes que um teste seu que não está muito bem construído, acontece algum problema ali, fica rodando eternamente, aí você tem que clicar aqui em parar e rodar novamente, além de você conseguir também fazer um filtro aqui, né. Posso fazer um filtro, ficar rodando somente o que eu quiser, além de fazer um debug, mas a extensão do JustRunner também tem debug, e o legal da gente estar utilizando o DevContainer é que o debug do Node vai conseguir acontecer com sucesso, porque o VS Code enxerga sempre o container, aqui também a gente está sempre enxergando o container, isso aqui é essencial. Aí você pode falar assim, poxa, mas se eu tiver um Node na minha máquina, mesmo rodando com o Docker, ele vai puxar aqui a minha NodeMod, mas vai que alguma coisa, ele use ali um pacote compilado, aí você está rodando com um sistema na sua máquina diferente, o container é do outro, roda o teste com a sua máquina, ele vai executar, mas vai dar algumas vicas ali, então por isso que é legal ter esse DevContainer, justamente para que as extensões enxerguem o container. Então fica isso aí também registrado aqui, para vocês poderem utilizar, mas grande parte do curso aí vai ser com o watch, conforme a gente já está fazendo ali com runTest-watch. Dá um enter aqui, ele executa todos os testes, se eu não fiz

**[04:17]** alguma mudança de errado aqui, mas na verdade é porque eu não mudei nenhum teste, ele já executou, ele vai gravando a execução, como eu não mudei nada até o último commit, então eu nem preciso executar porque tudo já passou, mas se eu quiser forçar a execução de novo aqui é só pressionar um A para poder rodar todos os testes, maravilha. Então vamos continuar essa saga, é isso aí e até a próxima.

---

← [Testando outras operações de Categoria](../m04-categoria-entidade/f344-m04-a06-testando-outras-operacoes-de-categoria.md) · [Sobre objetos de valores](../m04-categoria-entidade/f344-m04-a08-sobre-objetos-de-valores.md) →
