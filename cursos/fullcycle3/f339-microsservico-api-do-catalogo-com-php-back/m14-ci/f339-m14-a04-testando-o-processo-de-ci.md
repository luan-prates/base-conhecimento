---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "CI"
aula: 4
titulo: "Testando o processo de ci"
duracao: "05:52"
status: transcrita
conteudo_id: 11414
video_id: "2ccc8866-5fb7-4672-b965-d5064093a633"
temas: []
---

# Testando o processo de ci

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [CI](f339-m14-ci.md)

← [Criando workflow do github actions com elasticsearch](../m14-ci/f339-m14-a03-criando-workflow-do-github-actions-com.md) · [Corrigindo os bugs no processo de ci](../m14-ci/f339-m14-a05-corrigindo-os-bugs-no-processo-de-ci.md) →

## Transcrição

**[00:00]** Então agora a gente vai testar o nosso processo de CI. Então tem aqui o GitRub aberto, vou deixar ele aberto aqui, tudo certinho. Vou aumentar aqui o zoom pra gente ver. Beleza? Vamos criar essa branch chamada CI. Vou abrir meu terminal aqui. git checkout "-b", pra criar essa branch, já mudar de branch e já criar ela chamada CI. Beleza? Então está dentro da nossa branch CI. E agora eu vou fazer o commit. Posso fazer por aqui, pelo terminal, tanto faz, whatever. Então aqui eu vou criar a nossa CI. Já fiz o commit dentro da nossa branch CI, específico dela.

**[00:48]** Vamos usar um git push, mandar lá pra nossa origin, justamente a nossa branch CI. Enviou, se eu atualizo aqui, mostro aqui a nossa branch CI, aqui. E agora aqui na nossa branch CI, a gente vem aqui em Actions, e está rodando. Como eu disse, vai dar erro, mas é importante a gente entender esses erros aqui. Também necessitamos usar o nosso container, isso pode demorar um pouquinho, depende muito do GitRub no dia, quantidade de testes que está rodando ali, de backgrounds, enfim. Vamos aguardar todos os nossos passos, que é importante pra gente saber se em algum momento ele dá algum erro. Eu espero que ele só dê erro aqui, no momento que for importar os dados. Acho que importar os dados vai funcionar, acho, no momento dos testes.

**[01:35]** Enfim, vamos verificar. Agora a gente vai dar o erro, que é importante isso. Importante a gente ver se ele botou debug aqui também, do Verify Elasticsearch Connection From Root. Bem importante esse. Estamos na instalação das dependências. Vamos ver aqui. Olha, já deu um erro aqui. Então, deu um erro antes do previsto. É importante a gente ler os erros, mas veja que subiu o nosso container, fiz o checkout, se eu estou avançando PHP, e no momento de instalar as dependências, deu erro. Vamos ver qual foi o erro. Aqui. Olha. Olha só. O importante é que, lá no Elasticsearch Client Builder, no momento que a gente faz aquele set Base Authentication, lá a gente está passando o Username, e a gente está passando o Password do Elasticsearch.

**[02:29]** Porém, aqui eu vou trabalhar com o Elasticsearch sem Password, a gente nem colocou isso. Mas, o grande ponto é que lá espera esse string, e a gente passou NULL. Então, a gente precisa corrigir isso. Então, já achamos um bug. Bug importante. Por isso que é importante ter um processo CI. Por mais que o teste esteja rodando certo em local, veja que a nossa pipeline já pegou um erro. Não deixa de ser erro. Então, vamos corrigir isso. Onde está isso? A gente preparou aqui o nosso driver, para ficar bem isolado, para depender o mínimo possível desse pacote. E a gente pega esse valor aqui da nossa variável de config, do Elasticsearch. Vamos abrir essa variável. E, veja, a gente simplesmente pega essa variável de ambiente, e a gente nem setou um valor para ela.

**[03:14]** Então, agora não tem valor, e ela teve um valor default de NULL. Então, o que eu posso fazer? Eu simplesmente passo um valor default, sendo o string vazia. Só isso. A gente faz essa correção. Já achamos o fix. Beleza. Agora aqui a gente faz o push novamente, para rodar novamente o nosso processo de Cycle, a correção. Vamos ver, a gente já pegou o primeiro erro. Vamos voltar aqui em Actions, para ajeitar a nossa nova correção, e vamos ver o que acontece. Agora é só guardar de novo. Eu nem vou pausar o vídeo aqui, eu vou deixar rodando aqui, só para a gente pegar todos os eventuais erros aqui.

**[04:10]** Veja que está fazendo aquele ping. No momento que sobe aqui o nosso container. E, veja, a gente já pegou o primeiro erro. Então, a gente já pegou o primeiro erro. E, veja, a gente já pegou o segundo erro. E, veja, a gente já pegou o terceiro erro. No momento que sobe aqui o nosso container. Mostra qual porta está expondo. Já está instalando as dependências. Vamos ver aqui para baixo, porque a gente está perdendo os logs. Olha, foi um outro erro. Bem, agora foi no momento de importar. Então, já é um outro ponto. Enfim, a gente instalou as dependências. Olha aqui, esse ponto aqui, Verify Elasticsearch Connection from Host.

**[04:56]** Então, já está funcionando. Já está se comunicando com o nosso Elasticsearch. Na porta 32768. Beleza. Então, a gente conseguiu pegar essa porta de forma dinâmica. E o erro foi no momento de importar. Aí, aqui, vamos ver o que tem de erro. Ele falou aqui, No Alive Nodes Found in Your Cluster. Então, o grande ponto é, como a gente setou aquele valor fixo para os nossos clusters, lá no nosso variable de configuração, não deu certo. Porque a gente tem que pegar agora esse valor de uma variável de ambiente, que, inclusive, no nosso Workflow, a gente definiu ela como, deixa eu ver aqui o nome, a gente definiu essa variável de ambiente, que eu passo para lá, chamada Elasticsearch Host. Então, tem esse ponto que a gente tem que corrigir. Então, para essa aula aqui não ficar misturada, a gente ter as aulas com todas as correções, eu vou fazer microaulas com essas correções.

**[05:47]** Então, essa correção agora, a gente faz na próxima aula. Isso aí, e bora para a nossa próxima aula.

---

← [Criando workflow do github actions com elasticsearch](../m14-ci/f339-m14-a03-criando-workflow-do-github-actions-com.md) · [Corrigindo os bugs no processo de ci](../m14-ci/f339-m14-a05-corrigindo-os-bugs-no-processo-de-ci.md) →
