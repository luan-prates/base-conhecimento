---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Genre"
aula: 9
titulo: "Criando o unit test do repositório de genre"
duracao: "05:32"
status: transcrita
conteudo_id: 11425
video_id: "d1adbcdd-74a4-45aa-9968-bf66c211719c"
temas: []
---

# Criando o unit test do repositório de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Genre](f339-m15-genre.md)

← [Criando o caso de uso e testes de listagem de genres](../m15-genre/f339-m15-a08-criando-o-caso-de-uso-e-testes-de-listagem-de.md) · [Criando o repositório de genre](../m15-genre/f339-m15-a10-criando-o-repositorio-de-genre.md) →

## Transcrição

**[00:00]** Então, continuando agora, o que a gente vai fazer? Nossa camada de infra, que é justamente aquela comunicação com o Elasticsearch. Beleza. Com essa camada de infra novamente, a gente já tem tudo isso pronto, porém agora a gente tem que pensar como que a gente pode reaproveitar esse código, que é o seguinte. Deixa eu mostrar aqui primeiramente o código, só pra gente pensar em reaproveitamento. Eu já podia fazer esse aproveitamento agora, mas eu vou duplicar o código e depois a gente pensa em reaproveitar. Por quê? Eu vou fazer agora o nosso repositório, a nossa implementação real do repositório de general, e você vai ver que justamente é muito semelhante, muito semelhante mesmo. Não muda praticamente nada, porque como a gente tem os dados no Elasticsearch todos padronizados, todos padronizados, exatamente essa palavra, a gente tem todos os nossos dados regularizados, tudo certinho, tudo bem organizadinho. Embora o Elasticsearch permite a gente trabalhar de forma mais flexível, mas os nossos dados estão bem padronizados, inclusive os nossos testes também estarão todos bem padronizados. Então o que a gente pode fazer, e é interessante, é reaproveitar esse cara aqui. Então eu posso criar uma classe abstrata, que seria por exemplo um base repositor, e teria tudo que é comum entre todos os repositórios e simplesmente depois eu reaproveitaria. Então é essa a ideia. Então por ora, como eu disse, a gente vai refazer isso aqui do zero, e depois a gente reaproveita. Beleza? Estão feitos esses adendos, bora para a prática. Então vamos começar pelo nosso teste. Então tem aqui o nosso teste, obviamente eu vou copiar o teste, a gente não é bobo nem nada. Então a gente vem para o nosso... opa! Faço uma estreira aqui. Aqui tem o nosso teste. Vamos

**[01:46]** pegar aqui a nossa camada de infra, categoria e unit test. Beleza? Tem ele aqui, bonitinho, e obviamente esse cara aqui, a gente vai reaproveitar. Outro ponto interessante também é que o próprio framework test tem aqui, o test, ele é legal que a gente pode criar alguns helpers aqui, que pode reaproveitar em todos os testes. Eu já tenho aqui essa função Sampling, eu posso utilizar ela em vários lugares. Beleza? Beleza. Então vamos duplicar esse cara aqui primeiramente, depois a gente pode pensar em mudar alguma coisa, enfim. Eu poderia chamar uma função, mudaria apenas o parâmetro, onde teria apenas o índice a mudança. Beleza? Então vamos lá. Aqui eu vou dar um ctrl shift s, deixa só crescer o diretório primeiro, porque esse cara vai ficar dentro de genera, vou criar um diretório do folder chamado infra. Aqui dentro de infra. Aqui já vem um repositório. Beleza. Então vai ser essa estrutura. Vou dar um ctrl shift s, vou salvar esse cara aqui como nome de genera. Vou ver aqui o namespace. Está tudo certinho, acredito que sim. Beleza. E agora vamos trabalhar nesse nosso novo teste. Então, o que eu vou fazer? Normalmente aqui nesse place básico, vou ctrl h, onde tiver a categoria eu passo para genera. Onde tiver a categoria

**[03:29]** eu passo para generas. Não tem nenhum. Eu passo para generas. Beleza? Fiz o nosso place básico. Vamos ver o que tem de erro agora para a gente trabalhar em cima deles. A gente tem primeiramente um teste do find all, onde a gente cria um mock aqui da nossa interface. Aqui o metasearch. Verifico se está passando os valores certinhos, que é bem importante para verificar se o repositório realmente está passando os valores. A gente faz o nosso syspiz aqui também. A gente faz aqui o nosso return. Aqui o repositório está daneado, obviamente, porque esse cara não existe. E por enquanto o único erro é porque esse cara não existe. Se eu rodar o meu teste, ele vai falhar e tem que falhar mesmo porque essa implementação não existe. Em tese, o nosso teste aqui está pronto. Vamos conferir aqui de novo para ver se está realmente tudo certo. O teste está pronto. Mais ou menos pronto, porque aqui, por exemplo, a gente está trabalhando com um description.

**[04:32]** Aqui a gente retornou vazio. Aqui a gente está verificando a questão exception. Beleza? Verificar se realmente está estourando uma exception quando tenta encontrar um registro que não existe. E aqui a gente está fazendo um teste onde retorna alguma coisa. Uma estrutura certinha. Então o que ele vai retornar no caso de genro? Vou pegar aqui a nossa entidade. A gente tem o name, o id, o executive, as categorias e o createAt. Beleza. No caso eu preciso do name, o id, o executive a gente tem e o createAt. Perfeito. Eu posso tirar esse description. O restante está ok. Enfim, agora o nosso teste está pronto e na próxima aula a gente vai fazer a implementação do repositório. Então a gente vai criar esse cara aqui.

---

← [Criando o caso de uso e testes de listagem de genres](../m15-genre/f339-m15-a08-criando-o-caso-de-uso-e-testes-de-listagem-de.md) · [Criando o repositório de genre](../m15-genre/f339-m15-a10-criando-o-repositorio-de-genre.md) →
