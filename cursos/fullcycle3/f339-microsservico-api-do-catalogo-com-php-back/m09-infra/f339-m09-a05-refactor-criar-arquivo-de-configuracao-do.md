---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Infra"
aula: 5
titulo: "Refactor criar arquivo de configuração do elasticsearch"
duracao: "06:28"
status: transcrita
conteudo_id: 11146
video_id: "be933d94-ccdd-4731-9baf-4d152ffc86ed"
temas: []
---

# Refactor criar arquivo de configuração do elasticsearch

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Infra](f339-m09-infra.md)

← [Refatorar a conexão com o elasticsearch](../m09-infra/f339-m09-a04-refatorar-a-conexao-com-o-elasticsearch.md) · [Converter dados do elasticsearch para um array de entidades](../m09-infra/f339-m09-a06-converter-dados-do-elasticsearch-para-um-array-de.md) →

## Transcrição

**[00:00]** Próxima melhoria bem importante que a gente tem que fazer aqui agora é tirar essas variáveis aqui, especialmente informações sensíveis de banco de dados daqui, então o que eu posso fazer? Vou começar criando aqui um arquivo de configuração para não acessar diretamente uma variável de ambiente. Se eu interessar em ter um arquivo de configuração, vou chamar aqui de elasticsearch.pagepy, aí o que é relacionado ao elasticsearch eu jogo para cá, returne, e vamos ver o que a gente precisa aqui. Então a primeira coisa que eu preciso tirar daqui, esses hosts, então vou pegar esses hosts aqui e vou tirar eles dali, vou criar aqui uma nova opção chamada hosts, e o hosts vai receber justamente este valor aqui, então um array com todos os hosts do nosso elasticsearch.

**[00:51]** Beleza, definido aqui bonitinho, você vai dar uma instalação, mais um host, vem aqui e coloca aqui. E agora aqui eu faço config, aí eu pego o arquivo elasticsearch, que é o que a gente acabou de criar, e eu pego hosts, que é aqui hosts, só isso e nada mais. Próximo que eu vou mandar tirar daqui é esse username e o password, aí o username eu quero aqui, chamar de auth, que é o que eu vou colocar aqui, authentication, vou pegar esse username, authentication, aqui na authentication eu tenho o nosso username, e eu tenho o nosso password, aí essas informações eu vou trazê-las do arquivo .env, então vem aqui no nosso .env e cria essas entradas, mas por hora eu vou simplesmente pegar daqui, que é só mudar aqui, para pegar no arquivo elasticsearch, vou pegar dentro de authentication, assim que foi ficando melhor, então eu pego dentro de authentication o username, obviamente podia jogar com uma variável, vou pegar o username e eu vou pegar o password, beleza, vou tirar

**[02:31]** as informações sensíveis aqui, bem melhor, e agora o que a gente tem que fazer, tem que vir no nosso .env primeiramente para criar a entrada das variáveis, eu vou chamar essa variável elasticsearch, poderia ter o host, no caso eu botei o username, vou deixar apenas a entrada e o password, vamos criar as entradas aqui para combinar isso e no nosso arquivo .env eu duplico essas entradas, além que eu coloco as informações reais, então eu coloco o nosso usuário, que é elastic, e eu coloco o nosso password que é defaultpassword, legal?

**[03:21]** Feito isso, agora eu venho aqui e pego essa informação a partir do nosso .env e da variável que a gente acabou de criar, eu pego aqui o elasticsearch username e o outro eu pego o elasticsearch password, o que mais que a gente pode fazer aqui, eu vou para o repositório aqui no nosso appsearchproviders.gtf.org, legal? Eu posso deixar esse prefix aqui, do nosso índices, lá também, vamos ver aqui, posso criar em qualquer lugar aqui mesmo, prefix índices, e eu deixo o nosso prefix aqui, beleza?

**[04:18]** Vou só dar um espaço aqui para configuração e outro, é até mais fácil documentar também. E agora aqui, eu simplesmente vou em catena, com config, pego o elasticsearch e o nosso índice que eu acabei de criar aqui, prefix índices, perfeito? Vamos ver por que está dando erro, certo, o VSCode está bugando mesmo, vou tirar essas classes que eu não estou utilizando, especialmente o package, deixar apenas o nosso builder, e vamos testar isso aqui, olha, tem um erro, justamente aqui, é o erro mesmo, o que que eu vou fazer, vou deixar esse cara aqui de jeito, vou deixar assim, e aqui no construtor, eu pego o nosso div, paramos, na posição índex, eu passo isso, agora vai dar certo, pronto, atualizo, e funcionando normalmente, então veja aqui, está dando

**[06:02]** tudo certo, exatamente o que a gente precisa, então já deu uma refatorada interessante, eu deixei o mínimo de coisas aqui, beleza, acho que por enquanto, a refatoração é bem simples, a gente vai fazendo as refatorações bem passo a passo, sempre pensando o que que eu posso melhorar, e bom também que eventualmente eu vejo uma coisa que pode melhorar e você talvez veja outra coisa que é mais interessante melhorar, enfim, é isso aí, e bora passar para a próxima aula.

---

← [Refatorar a conexão com o elasticsearch](../m09-infra/f339-m09-a04-refatorar-a-conexao-com-o-elasticsearch.md) · [Converter dados do elasticsearch para um array de entidades](../m09-infra/f339-m09-a06-converter-dados-do-elasticsearch-para-um-array-de.md) →
