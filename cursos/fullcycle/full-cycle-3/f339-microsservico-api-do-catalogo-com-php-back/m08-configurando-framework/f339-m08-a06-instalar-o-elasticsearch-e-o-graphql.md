---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Configurando Framework"
aula: 6
titulo: "Instalar o elasticsearch e o graphql"
duracao: "02:59"
status: transcrita
conteudo_id: 11074
video_id: "b27ad24e-3372-41c2-99a7-20d026c92d67"
temas: []
---

# Instalar o elasticsearch e o graphql

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Configurando Framework](f339-m08-configurando-framework.md)

← [Trazer coração do projeto para o framework](../m08-configurando-framework/f339-m08-a05-trazer-coracao-do-projeto-para-o-framework.md) · [Boas-vindas ao capítulo de infra](../m09-infra/f339-m09-a01-boas-vindas-ao-capitulo-de-infra.md) →

## Transcrição

**[00:00]** Então a ideia desse módulo aqui é deixar o nosso projeto Laravel o mais pronto possível. Agora o que eu vou fazer já para adiantar o que a gente vai precisar no futuro? Eu vou fazer a instalação de alguns pacotes dependendo do que a gente vai precisar para trabalhar, por exemplo, com o Elasticsearch. Então eu vou utilizar este pacote oficial da própria Elastic. É importante utilizar pacotes oficiais, recursos oficiais, porque são mais bem avaliados, tem mais olhos em cima, tem mais mantendedores, veja que tem bastante commits. Recentemente recebe atualizações, correções de bugs. Enfim, então vou utilizar esse carinha daqui, bem fácil utilizar ele. Por enquanto eu vou simplesmente fazer a instalação, aí depois quando a gente realmente for utilizar, aí a gente faz esse processo de configuração. Porém a gente vai usar um processo de configuração bem interessante, com bastante detalhes em segurança, que o nosso caso, o nosso Elasticsearch tem password de full, então a gente precisa passar isso.

**[00:54]** Enfim, então por hora vamos simplesmente fazer a instalação deste cara. Vem aqui o nosso projeto, acessa o nosso terminal e faça a instalação dele. Compose the file, Elasticsearch, Elasticsearch. É importante para a gente ver se sai de algum erro, para ver se o nosso ambiente não tem nenhum tipo de deficiência em relação a esse pacote, em relação as dependências dele. O próximo que a gente vai precisar, eu só vou usar um commit aqui. O próximo que a gente precisa é esse daqui para trabalhar com GraphQL. Antes disso, é importante lembrar, o Largo tem um client HTTP. Eu conseguiria fazer a consulta no Elasticsearch diretamente com o client HTTP de full do Largo.

**[01:41]** Funcionaria muito bem, porém com essa carência ele dá alguns benefícios mínimos, mas dá. Talvez ao longo do curso eu mostre como a gente faz uma request HTTP, como a gente fez lá na configuração do Elasticsearch, que eu mostrei como a gente mostra todos os ítens de um índice, então eu conseguiria fazer daquela forma, mas esse pacote dele dá alguns mínimos a mais. Enfim, então agora eu vou fazer a instalação desse cara aqui para trabalhar com GraphQL no Largo. É um bem simples de utilização dele também. Hoje eu vou fazer a instalação e configuração dele. Vamos publicar os arquivos de configuração. Então passo a instalação desse cara, rebind GraphQL Largo. Uma vez que fizemos a instalação, a gente vai publicar ele aqui.

**[02:31]** Vou publicar o arquivo de configuração. Publicou. E aqui a gente vai dar uma conferida, ver como que ele ficou. Aqui na configuração temos o nosso GraphQL. Por hora eu vou deixar de full. E depois, conforme a gente vai trabalhando, a gente vai adicionando as nossas features desse projeto. Mas o importante nesse momento é deixar tudo configurado. Ou seja, pelo menos as configurações iniciais, os pacotes iniciais que a gente vai precisar, já deixou tudo encaminhado. Então é isso aí e bora para a nossa próxima aula.

---

← [Trazer coração do projeto para o framework](../m08-configurando-framework/f339-m08-a05-trazer-coracao-do-projeto-para-o-framework.md) · [Boas-vindas ao capítulo de infra](../m09-infra/f339-m09-a01-boas-vindas-ao-capitulo-de-infra.md) →
