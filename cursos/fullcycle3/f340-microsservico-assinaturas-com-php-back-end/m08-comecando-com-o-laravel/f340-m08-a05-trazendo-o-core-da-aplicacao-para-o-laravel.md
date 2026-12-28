---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Começando com o Laravel"
aula: 5
titulo: "Trazendo o core da aplicação para o laravel"
duracao: "04:58"
status: transcrita
conteudo_id: 12876
video_id: "3690765d-0f90-4044-9dab-fb021e07e5dd"
temas: []
---

# Trazendo o core da aplicação para o laravel

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Começando com o Laravel](f340-m08-comecando-com-o-laravel.md)

← [Criando alguns alias no VSCode](../m08-comecando-com-o-laravel/f340-m08-a04-criando-alguns-alias-no-vscode.md) · [Criando e validando a conexão do banco laravel ao banco de dados postgres](../m08-comecando-com-o-laravel/f340-m08-a06-criando-e-validando-a-conexao-do-banco-laravel-ao.md) →

## Transcrição

**[00:00]** Então agora o que a gente tem que fazer? Eu vou pegar aqueles arquivos que a gente já tem desenvolveu até então só com PHP puro e agora a gente vai trazer pra dentro dessa estrutura do Larval Então vamos trazer aqui primeiramente o core, verificar se tá tudo ok Então, vamos abrir aqui ó, uma nova guia, novo guia no terminal Meus arquivos estão dentro de... Aqui eu tenho todos os arquivos, tá dentro de Pulse Cycle 3 Pulse Cycle 3, dentro de Microservice Prescription Certo, então tem aqui todos os arquivos, tá aqui ó, bonitinho Eu vou copiar primeiramente, deixa eu pegar aqui Eu vou copiar primeiramente aquela imagem pra cá, porque ela ajuda bastante a gente entender o nosso fluxo onde a gente tá trabalhando no exato momento Então, vou dar um CP, copio aqui ó, aquela imagem ali, chamada Clean Architecture, pra cá Vamos ver aqui ó, pode ver que moveu pra cá bonitinho Beleza, ajuda a gente bastante a localizar o que a gente tá fazendo no momento Agora eu vou dar um CP-R Vou copiar de forma recursiva todos os arquivos e diretórios De...

**[01:22]** Source Pra cá Esse trouxe Monta aqui o nosso source, bonitinho, beleza, tudo bom Gostei de remover esse exemplo, foi só pra mostrar que o nosso... Quando a gente tava desenvolvendo, foi só pra mostrar que o nosso Composer Autoload com a PSR-4 tava funcionando certinho Então eu deixo ele daqui Próximo passo, eu venho aqui no nosso Composer.json e no nosso Autoload PSR-4 A gente tem que incluir também aquele path Então vamos incluir aqui embaixo, pode ser? Então ali o namespace é source Ou deixei source ou core? Foi core né?

**[02:08]** Certo, então core E aqui a gente passa o path, onde tá o nosso arquivo, tá dentro de source Source core Beleza O que que eu vou fazer aqui ó? Vou dar um Composer.json.Autoload, pra ver se tá tudo ok Se for um warning a gente já corrige agora Basta guardar Ele tá fazendo autoload de todos os arquivos, inclusive a gente incluiu 9 diretórios agora Fiz um health check ali e tá tudo ok Beleza Tá tudo certo Se você quiser testar já pode vencer no teu próprio public index Vou fazer um teste mesmo, vou criar uma rota, enfim Só pra importar algum arquivo do Discord E pra finalizar, eu volto aqui Agora eu vou copiar os arquivos de testes Então a gente copiou o nosso source, agora eu vou copiar aqui os nossos testes Para cá também Ver se estragou alguma coisa, se continuou tudo certo Testes, ó, tá aqui todos os nossos testes Meu patch que não é modificado, a gente já verifica se não quebrou nada né Testcase Enfim, aí o que que a gente pode fazer agora pra testar?

**[03:29]** Eu vou rodar aquele nosso comando que a gente criou, que é leilas É o nosso composer check, que ele modifica os arquivos Aplica neopint e especialmente, olha só, mudou muita coisa E rodou todos os nossos testes, então veja que funcionou certinho Sem erro algum Maravilha Bom, ele já corrigiu todos os nossos códigos aqui pra deixar certinho com as paces Esse arquivo aqui, esse patch Eu não vou comitar ele Então o que que eu vou fazer aqui, só pra finalizar, pra deixar claro Esse cara aqui, eu vou desfazer as alterações que ele aplicou e esse aqui também Baixo ele aqui Aqui ó, o patch, só pra ver o que que mudou Tava assim, ele comentou, eu vou desfazer este E o testcase também Certo Desfiz as alterações desses dois Roda aqui de novo o nosso composer check, ver se os testes continuam funcionando normal Espero que continue, e tá tudo normal Então agora a gente trouxe pra essa aplicação aqui justamente o nosso core Então, tá tudo ok Agora é simplesmente comitar e começar a trabalhar Então é isso aí e bora continuar

---

← [Criando alguns alias no VSCode](../m08-comecando-com-o-laravel/f340-m08-a04-criando-alguns-alias-no-vscode.md) · [Criando e validando a conexão do banco laravel ao banco de dados postgres](../m08-comecando-com-o-laravel/f340-m08-a06-criando-e-validando-a-conexao-do-banco-laravel-ao.md) →
