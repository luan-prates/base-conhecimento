---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "ELK (Elastic Search)"
aula: 4
titulo: "Criar gráficos dos logs no kinaba"
duracao: "04:48"
status: transcrita
conteudo_id: 11782
video_id: "18d775b9-3823-4920-9a18-c97a734a7e90"
temas: []
---

# Criar gráficos dos logs no kinaba

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [ELK (Elastic Search)](f339-m18-elk-elastic-search.md)

← [Jogar logs do laravel para o logstash com udp](../m18-elk-elastic-search/f339-m18-a03-jogar-logs-do-laravel-para-o-logstash-com-udp.md) · [Boas-vindas ao módulo de autenticação e autorização com keycloak](../m19-keycloak/f339-m19-a01-boas-vindas-ao-modulo-de-autenticacao-e.md) →

## Transcrição

**[00:00]** Então, o que eu simplesmente peguei no arquivo de configuração que eu tinha, desse nosso logstash.conf, simplesmente peguei, colei aqui e veja que funcionou, já tá funcionando. Era talvez um detalhe bem simples que eu acabei deixando passar batido, mas que agora funcionou. Talvez um nome desenhado, um S trocado aqui, enfim. Agora tá o quê? Tá gerando meus logs certinhos. Por isso que eu acho importante você entender, de maneira como funciona a geração de logs, mas depois você simplesmente copiar esses arquivos pra dentro do seu projeto. Beleza. Feito isso, vamos só conferir com os nossos serviços, que a gente tem aqui. Nós temos aqui o nosso índice, tá aqui, veja que ele gerou bonitinho, com a data atual, bom que cada dia ele vai gerar com um índice diferente. Aqui o meu Kibana, certinho.

**[00:45]** Eu abro aqui, por exemplo, o 92, veja que eu vou gerar esse que você tá funcionando, você pega o 9600, veja que aqui tá funcionando também. Beleza, tá respondendo aqui, é justamente o Logstash, e agora o que a gente vai fazer? A gente pode vir aqui no Kibana, pra ficar visualizando as datas de forma mais simples, vamos vir aqui no Kibana, vamos vir aqui, no final aqui, em Stack Manager, beleza, aqui a gente tem os nossos índices, então aqueles índices que a gente tá visualizando pelo browser, diretamente pelo Elasticsearch, agora a gente consegue visualizar por aqui, tá aqui, e o legal é que ele vai empilhando aqui os logs, de acordo com como vai chegando, aqui tem todos os logs, todas as informações, aqui um ponto interessante, se eu quiser ver os logs, vamos ver aqui, sai aqui o nosso índice, e só para curiosidade mesmo, eu pego esse índice aqui, eu quero ver os detalhes dele, então eu coloco esse índice aqui, barra índice, barra search, e tá aqui, mostra todas as informações dele, todas as informações do log, tá aqui ó, debug, larvel, chain, enfim, tem tudo aqui, todas aquelas informações estão aqui, beleza, só mostrando que é possível visualizar todos esses dados por lá, mas provavelmente pelo Kibana é melhor, a gente tem aqui os logs do Kibana, bonitinho os logs, certinho, o que a gente vai fazer, eu vou vir aqui ó, e é um index partner, então eu tenho aqui o Kibana, index partner, já tem aqui onde a gente tinha criado antes de outros projetos, outros testes, a gente pega aquelas iniciais lá, sem a data, aqui na data eu coloco um asterisco, para ele ir criando vários partners, aqui eu falo quais

**[02:27]** filtros eu quero que peguem, vou falar que eu não sei qual que eu quero pegar, vou pegar essa opção aqui, e pronto, então eu criei esse padrão aqui, se eu quiser remover alguma coisa que não é útil para mim, que não é relevante, eu posso simplesmente remover aqui para mim, e tá tudo certo, uma vez a gente criou isso, a gente consegue criar um dashboard, então a gente vem aqui na home do Elasticsearch, em que usa o dashboard, veja que não tem nenhum, então vamos criar uma nova visualização, tem várias opções de dashboard, agora que a gente escolhe aquele padrão que a gente acabou de definir, que é o nosso app lá, o Logstash, beleza, tá aqui, eu posso colocar quais informações que são úteis para mim, são relevantes, e aqui a gente escolhe qual tipo de gráfico eu quero montar, por exemplo, eu gosto desse area, ele é bem legal, certo, eu posso pegar qualquer outra informação disponível dele aqui para mim, beleza, vou pegar aqui os recordes, passo para cá os registros, tem 11 registros, certo, a gente pega qualquer informação aqui, tem 11 registros, aí eu defino o tipo de visualização que eu quero, se eu quero simplesmente mostrar um contador, que é a quantidade de logs que tem aqui, ou eu quero esse area, que é o que eu quero, tem 11 logs aqui, beleza, vamos ver se existe, posso salvar, e tá aqui, então na data de hoje tem 11, na data de amanhã vai ter 5, vai ter 4, vai ter 3, vai ter 2, enfim, então ele vai jogar esses logs daqui certinho para a gente, é um dos tipos de gráficos que eu posso montar, eu posso montar um gráfico de pizza, posso montar outro tipo de gráfico, aí fica o seu critério, vamos escolher aqui qual que é o nosso partner, ou seja, o padrão de log que eu quero gerar, escolho o que que

**[04:10]** eu quero pegar aqui, no caso pegar o timestamp, se eu quiser outra informação que tem dentro desse log, pegar os records, passo para cá, agora vou montar um, por exemplo, com este, que tá aqui, obviamente que tá meio sem graça de visualizar, porque eu tenho poucos registros, mas se eu quiser apresentar um total, poderia até aqui, aí até o total aqui por dia, acho que assim fica mais interessante, que conforme vai tendo outros dias, ele vai mudando isso aqui, lembrando que tudo aqui é personalizável, tá aí, então tem dois gráficos aqui, bem simples, só para mostrar o nosso total de logs, então é isso aí, e bora continuar.

---

← [Jogar logs do laravel para o logstash com udp](../m18-elk-elastic-search/f339-m18-a03-jogar-logs-do-laravel-para-o-logstash-com-udp.md) · [Boas-vindas ao módulo de autenticação e autorização com keycloak](../m19-keycloak/f339-m19-a01-boas-vindas-ao-modulo-de-autenticacao-e.md) →
