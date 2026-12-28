---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "CLI"
aula: 4
titulo: "Importar dados da base de testes para o elasticsearch"
duracao: "07:14"
status: transcrita
conteudo_id: 11216
video_id: "78555c64-9928-4d18-8518-a872f0d6f992"
temas: []
---

# Importar dados da base de testes para o elasticsearch

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [CLI](f339-m12-cli.md)

← [Mudar a interface do elaticsearch para criar índices](../m12-cli/f339-m12-a03-mudar-a-interface-do-elaticsearch-para-criar.md) · [Boas-vindas ao módulo de testes e2e](../m13-teste-e2e/f339-m13-a01-boas-vindas-ao-modulo-de-testes-e2e.md) →

## Transcrição

**[00:00]** agora o que a gente vai fazer? a gente vai pegar aqui o nosso arquivo de dump ou seja, os arquivos de dump que a gente tem aqui dentro de teste dump aqui o nosso arquivo foi importado e agora a gente vai portar ele pra dentro do Elasticsearch vamos lá para isso então vamos criar um novo comando php artisan make 2.command vou chamar esse comando agora de, por exemplo import data elasticsearch o 2h ali não tem problema renomei aqui nomei primeiramente o arquivo e agora a classe o nome aqui já está ok e eu também vou receber qual o índex que é pra importar poderia deixar importar todos? poderia ser uma alternativa eu pegaria todos os arquivos que a gente tem de dump e criaria os índices com o nome dos mesmos arquivos do dump, poderia ser interessante vou chamar esse cara aqui de import data beleza reclamando do nosso client do Elasticsearch, a gente não criou ele aqui ainda

**[02:57]** então tem que criar o nosso construtor, deixa eu copiar daqui facilitar pra gente importar essa classe perfeito vamos colocar o nome de import ele vai criar, aqui é só pra ele vai reescrever o nosso índice quando ele for importar, ele vai importar pra dentro do próprio índice ou seja, dentro do próprio índice que já existe, no caso eu estou deixando aqui com o prefixo import, só pra gente saber qual foi importado e qual não foi por que? se eu olhar aqui no navegador nós temos esses índices aqui, são os defaults então a gente exportou esse daqui, e agora nós vamos importar o novo, ele vai importar com o mesmo nome porém com o prefixo import, só pra gente ter a diferença de qual que é qual beleza e vamos testar é exatamente isso que a gente precisa, aqui está tudo documentado bem simples de entender esse código, é só colocar o nome de after por que a estrutura que a gente trabalhou até então do Elasticsearch, que tem o identity.hits identity.hits tem outro hits, identity.hits tem os conteúdos identity.after, aí sim tem o próprio conteúdo cada categoria, de cada registro e agora testar esse cara aqui então vamos o comando é php arsan app import data elasticsearch e o nome do índex o nome do índex é este daqui e o nome do arquivo também vamos testar isso agora

**[04:39]** e vamos ver se vai conseguir criar esse cara aqui no elasticsearch vamos colar aqui e vamos ver está importando, nenhum erro, sinal que provavelmente deu certo então abro aqui o elasticsearch e tem o novo índex aqui ó e está aí, com 10 registros, os 10 registros que foram exportados ele importou com sucesso então funcionou certinho a nossa lógica, ele conseguiu importar se eu quero ver os detalhes desse cara posso fazer isso aqui vou olhar pelo próprio navegador, mas isso não faz, eu coloco o nome do índex barra, underscore, search e está aqui os dados, tudo bonitinho dend after é desse jeito que agora a gente vai conseguir tanto importar nossos dados, ou seja, quando for fazer o teste antes de fazer o teste, a gente roda esse comando que vai lá e importa os dados que estão em dump e antes de, ou toda vez que for fazer um teste a gente roda pra vocês, olha, colocou um barra N aqui a gente poderia remover isso, mas aqui só pra gente estar aqui pra trabalhar já está ótimo se você quiser remover esse barra N aqui a gente pode dar um trim ali, ou remover e dar um strreplace no barra N enfim, porque evita erros é importante também aqui ó, onde ele está pegando esse valor, a gente pode pegar no value e dar um trim aqui eu dou um trim e eu posto aqui um strreplace aqui eu passo o que eu quero encontrar

**[06:23]** então eu falo que onde tiver um barra N que eu quero colocar eu posso pegar esse valor barra N que eu quero colocar nada nisso, perfeito vou chamar esse cara aqui de import2 só pra ver se o import está certinho eu vou rodar aqui o comando de novo importou import2 agora todos os nossos values não tem mais aquele valor então deu certinho perfeito

---

← [Mudar a interface do elaticsearch para criar índices](../m12-cli/f339-m12-a03-mudar-a-interface-do-elaticsearch-para-criar.md) · [Boas-vindas ao módulo de testes e2e](../m13-teste-e2e/f339-m13-a01-boas-vindas-ao-modulo-de-testes-e2e.md) →
