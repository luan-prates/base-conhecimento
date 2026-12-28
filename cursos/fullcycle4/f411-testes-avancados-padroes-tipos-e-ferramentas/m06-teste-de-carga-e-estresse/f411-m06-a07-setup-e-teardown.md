---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Testes avançados: Padrões, tipos e ferramentas"
modulo: "Teste de carga e estresse"
aula: 7
titulo: "Setup e Teardown"
duracao: "06:42"
status: transcrita
conteudo_id: 16058
video_id: "a33844c8-a4a7-4a80-9e63-bd30f0ff20b3"
temas: []
---

# Setup e Teardown

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Testes avançados: Padrões, tipos e ferramentas](../f411-testes-avancados-padroes-tipos-e-ferramentas.md) › [Teste de carga e estresse](f411-m06-teste-de-carga-e-estresse.md)

← [Checks](../m06-teste-de-carga-e-estresse/f411-m06-a06-checks.md) · [SharedArray](../m06-teste-de-carga-e-estresse/f411-m06-a08-sharedarray.md) →

## Transcrição

**[00:00]** Pessoal, adicionei duas funções aqui no nosso arquivo de testes, que são as funções de setup e de turn-on. Como o próprio nome sugere, a função de setup é executada antes de fato da execução dos nossos stages, ou de acordo com o que nós definimos aqui em options. Então, antes de executar essa função default pela primeira vez, o K6 executa a função setup. E observe que eu estou retornando aqui um valor. Então, quando nós retornamos um valor dentro da função de setup o cá 6 armazena esse valor e o que é interessante é que quando um novo virtual e usar é criado o cá 6 cria uma cópia desse valor retornado pela função e disponibiliza aqui dentro da função de fogo então nós conseguimos receber essa informação que foi retornada no setup aqui dentro.

**[00:46]** Então aqui nesse Deira eu vou ter agora o token e o payload. Lembrando que para cada usuário virtual é criada uma cópia desse valor. O K6 executa a função setup uma única vez, armazena esse valor e à medida que ele adiciona usuários virtuais, ele cria cópias deste valor aqui retornado pela função, certo? É importante ter isso bem claro enquanto você estiver desenvolvendo os seus testes, porque isso pode aumentar muito o consumo de recursos quando você estiver executando os testes. Se você tiver mil usuários virtuais, serão criadas mil cópias do que você retornar aqui na função setup. Entãoias do que você retornar aqui na função setup. Então imagina que você retorne o conteúdo de um arquivo JSON que você acabou de ler. Você está testando, por exemplo, a criação de pedidos e você tem os payloads para a criação desses pedidos em um arquivo JSON de 1 MB, por exemplo.

**[01:40]** Se você tem mil usuários virtuais, você vai estar criando cópias deixa arquivo mil vezes para cada um desses usuários tá então que isso fique bem claro nós veremos uma forma de nós utilizarmos isso porém era em outra aula tá e agora nós conseguimos então fazer a utilização de cedeira eu coloquei aqui tolki porque algo que nós vamos precisar várias vezes, é algo bem comum, uma necessidade comum quando nós estamos testando APIs. Aqui eu estou colocando o valor hardcode, porém, você poderia, sem nenhum problema, utilizar o módulo HTTP com as suas credenciais, é claro que essas credenciais teriam que estar ali em variáveis de ambiente, então você obteria o token, essa chamada seria feita uma única vez e você reutilizaria esse mesmo token durante toda a execução dos seus testes.

**[02:29]** Mas aqui eu estou colocando de forma hardcode. E eu consigo então passar esse token da seguinte forma, nós conseguimos passar parâmetros aqui para a chamada do nosso GET. Primeiro eu vou criar essa constante de parâmetros, dessa forma, obtendo o token, acessando aqui data.token, tá? Dentro de parâmetros nós temos os headers e eu estou utilizando o header de authorization. E aqui basta eu passar, então, os parâmetros. Agora, eu vou pegar aqui também um id de forma aleatória, não de forma aleatória, tá? Vou mostrar pra vocês uma forma interessante nós obtemos nós temos aqui o nosso payload então nós vamos precisar obter aqui o o ID a partir de beira ponto pelo de mais qual o índice Nossa sessão nós poderíamos utilizar mev renda o aqui e seria então de forma aleatória multiplicando pela quantidade de itens dentro do nosso nossa Rei porém nós conseguimos utilizar o que é chamado aqui de variáveis de execução de contexto tá ou variáveis contexto de execução nós podemos importar aqui esse exec nos nossos testes então deixa eu pegar aqui essa informação exec beleza deixa eu voltar aqui importar para que eu não esqueça e agora nós conseguimos acessar todas essas variáveis de contexto.

**[03:47]** Então, nós conseguimos, por exemplo, obter a informação de quantos usuários virtuais ativos nós temos na execução do nosso teste, quantas iterações foram completadas, foram interrompidas. Essas daqui são todas relacionadas à instância onde está executando o K6, porque nós podemos também executar o K6 de forma distribuída nós temos informações relacionadas a cenário falaremos sobre cenários um pouco mais adiante tá e temos também aqui informações relacionadas aos usuários virtuais eu gostaria de utilizar melhor dizendo essa variável aqui que é a interação na instância. Então, para cada usuário virtual, nós teremos essa variável aqui que indica em qual interação que aquele usuário virtual está naquele momento, tá? Então, deixa eu pegar essa variável aqui e agora eu vou utilizá-la como o índice do meu data, tá? Então, exec deu o iterations, iteration em instância. E é claro que nós temos um problema aqui tá porque se nós tivermos mais de mil interações nós vamos tentar acessar um índice que não existe aqui no nosso Array porém nós conseguimos contornar isso utilizando a função de módulo e utilizando aqui beira.com.br dessa forma nós não teremos mais nenhum problema nós podemos agora então simplesmente logar o nosso id para nós vermos isso funcionando na prática beleza, e agora nós podemos fazer essa concatenação da seguinte forma vamos concatenar aqui utilizar a interpelação de string e beleza, temos aqui o nosso ID.

**[05:27]** E eu acho que é isso, tá? Observe também que eu consigo receber esse data dentro do ternal. Então, vamos executar agora. Beleza, os nossos testes estão sendo executados. Vamos dar uma olhada aqui nos logs. E nós temos aqui os nossos logs sendo exibidos sem nenhum problema, tá? Observe que vai incrementando aqui de acordo com a execução isso é esse incremento é para cada usuário virtual porque nós estamos utilizando a variável do contexto a variável de contexto relacionado ao usuário virtual e nós tivemos aqui a execução sem nenhum problema o status foi de 200 em todas as nossas requisições e todos os nossos resultados não foram uma lista vazia. E aqui nós temos também o log do turn down, observe também que ele foi executado uma única vez.

**[06:14]** Nós temos aqui também no começo, deixa eu verificar, eu pensei que eu tinha colocado aqui um log de setup, não coloquei, mas deu para entender aqui a lógica, o setup executado uma vez, o ter-dau executado uma vez, muito útil quando você estiver, por exemplo, tentando, precisando obter uma credencial de acesso. Dessa forma, nós estamos dando o exame dessa aula, na próxima aula nós vamos dar uma olhada em como nós conseguimos otimizar o carregamento de informações para nós não criarmos essas cópias para cada usuário virtual. Vejo você lá!

---

← [Checks](../m06-teste-de-carga-e-estresse/f411-m06-a06-checks.md) · [SharedArray](../m06-teste-de-carga-e-estresse/f411-m06-a08-sharedarray.md) →
