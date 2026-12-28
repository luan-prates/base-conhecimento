---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Configurando Framework"
aula: 5
titulo: "Trazer coração do projeto para o framework"
duracao: "05:10"
status: transcrita
conteudo_id: 11073
video_id: "c913f477-56ad-4207-a48d-2c23a72f4128"
temas: []
---

# Trazer coração do projeto para o framework

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Configurando Framework](f339-m08-configurando-framework.md)

← [Produtividade extrema com php no vscode](../m08-configurando-framework/f339-m08-a04-produtividade-extrema-com-php-no-vscode.md) · [Instalar o elasticsearch e o graphql](../m08-configurando-framework/f339-m08-a06-instalar-o-elasticsearch-e-o-graphql.md) →

## Transcrição

**[00:00]** Agora a gente vai usar algo bem importante que é o seguinte, a gente vai copiar aquela estrutura, eu poderia fazer isso offline, mas eu vou fazer aqui, obviamente se você quiser pular essa aula aqui fica à vontade, mas o que que eu vou fazer, basicamente eu vou copiar aquela estrutura que a gente fez até então, utilizando simplesmente PHP, pra dentro da nossa estrutura do larvel. Então, vou dentro aqui do diretor atual, do nosso projeto aqui, vou comentar aqui pra gente ver. Aí nós temos aqui, no nível anterior, nosso app.php, nós vamos aqui, veja que nós temos tudo aqui. O que que eu vou fazer, eu vou pegar aqui o nosso core, veja que eu preciso copiar pra cá, então eu vou dar um cp, menos e, pra copiar recursivamente, pra dentro do projeto atual, então, pronto. Então, se olha aqui, já trouxe aqui o nosso source, a gente já trouxe o core, agora vai ter que trazer os testes também.

**[00:50]** Então, repita esse processo, só que agora eu vou pegar o nosso diretório testes e vou trazer pra cá também. Posso até fechar aqui, e tá aqui todos os nossos testes, maravilha. Então, a gente já tem aqui a nossa dinâmica bem encaminhada. Legal? O que que eu preciso fazer, algo importantíssimo, se eu rodar os testes, provavelmente vai dar falha, porque esse diretório ainda não tá mapeado no nosso composer, então vamos mapear isso, então vem aqui no nosso composer, então nós temos o nosso autoload, e agora a gente vai mapear aqui, pra dentro de core, então esse é o alias, para o diretório, source, core, não score, core, beleza, então a gente mapeou pra cá, vem aqui, dou um ctrl j pra abrir o meu terminal, e dou um composer prompt autoload, só pra mapear os arquivos, se tiver algum erro ele já fala aqui pra mim, tá tudo certo, maravilha, e já vamos testar aqui então.

**[01:55]** Vem aqui em testes, unit, abrir qualquer arquivo aqui, vamos pegar aqui validations, domain, enfim, vou dar um alt j pra rodar esses testes, e passou, beleza. Vamos pro próximo, alt j, tá passando bonitinho, posso aqui, poder até mesmo no nosso composer.js, é o que a gente fez no projeto PHP, que foi interessante, vem aqui, e criar o nosso alias, compositor.js, posso criar aqui o nosso scripts, já tem isso, não tem, vai qualquer lugar mesmo, seção scripts, não tá errado, scripts, deixa eu ver se já tem um script, já tem aqui, eu to clicando nele, onde tá o erro, dou um ctrl z aqui, removo isso, vem aqui pra seção de scripts, aqui em scripts eu vou criar aqui um atalho, chamado teste, quando rodar teste, vai rodar pra mim, o comando, ponto barra vendor, pin, e aqui eu passo o binário do teste, tá vendo, eu podia até criar aqui um, duplicar isso, ctrl shift z pra baixo, uma teste coverage, ou simplesmente coverage, não faz, e vai passar aqui, ó, eu falei que menos menos, coverage, beleza, e agora, se eu simular um composer, teste, que rodou todos

**[03:42]** nossos testes, se eu dou um composer, teste, coverage, passou também a nossa coverage, pra ver a nossa cobertura de testes, então, a gente viu que o nosso atalho ficou bem legal. Enfim, todos os nossos testes estão passando, isso é importante, tá tudo ok, todas as dependências estão ok também, aquele pacotezinho que a gente utilizou aqui, especialmente naquele caso, o ID, o nosso velho obispo, o ID, a gente utilizou esse cara daqui, ele já vem instalado por default no larval, obviamente você pode instalar esse pacotezinho, sem problema algum, pode instalar ele, vai funcionar também, mas ele já vem no core do larval, então facilita aqui pra mim, obviamente, se você quiser instalar justamente pra dar um lock na versão, pra deixar bem claro que realmente precisa dessa versão, pode instalar aqui com sucesso.

**[04:33]** Vamos instalar aqui pra deixar tudo certinho, o nosso setup bem redondinho, vou abrir meu terminal, aqui eu rodo o composer, require, o ID, vou rodar os testes aqui de novo, depois pra conferir se não quebrou nada, mas não vai ter quebrado nada mesmo, então aqui eu vou dar um composer, teste, e tá passando tudo certinho, porém agora a gente deu um lock aqui no nosso projeto também, um lock que agora deixou bem claro que esse carinha tá como dependência, então tá aí ó, perfeito, enchei o que a gente precisa e bora pra nossa próxima aula.

---

← [Produtividade extrema com php no vscode](../m08-configurando-framework/f339-m08-a04-produtividade-extrema-com-php-no-vscode.md) · [Instalar o elasticsearch e o graphql](../m08-configurando-framework/f339-m08-a06-instalar-o-elasticsearch-e-o-graphql.md) →
