---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Keycloak"
aula: 9
titulo: "Corrigir testes após o uso do keycloak"
duracao: "04:23"
status: transcrita
conteudo_id: 11988
video_id: "b481af1a-ad4c-4bd9-86d1-f206035e8ef1"
temas: []
---

# Corrigir testes após o uso do keycloak

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Keycloak](f339-m19-keycloak.md)

← [Autorização com keycloak](../m19-keycloak/f339-m19-a08-autorizacao-com-keycloak.md)

## Transcrição

**[00:00]** Continuando aqui, o que a gente vai fazer agora? Justamente corrigir nossos testes, porque se eu venho aqui agora e rodo nossos testes, vou rodar para aqui mesmo, PHP, Artisan, teste e vai ver que uma série de testes falhou, especialmente o Gen2End e o GraphQL. Falhou realmente tem que falhar mesmo. Eu vejo que os demais passou, mas o Gen2End e o GraphQL falhou, perfeito. Também poderia rodar os testes aqui pelo atalho. Depois vou conferir os meus atalhos de novo. Tem que abrir um teste para conseguir rodar os testes. Vejo que está falhando. Realmente tem que falhar mesmo. É isso que eu preciso. Agora que os testes estão falhando, o que a gente vai fazer? Vamos corrigir isso. Existem algumas estratégias para fazer isso. Como a gente está utilizando o test aqui, uma das estratégias que a gente pode adotar é vir antes dos testes. Não tem como fazer isso em todos os testes, eu tentei fazer diretamente no arquivo test e aplicar isso em todos, mas não deu certo.

**[01:28]** A gente vai utilizar aqui os hooks, então beforeEach, antes de cada teste a gente pode passar com a arrow function, e aqui eu vou fazer o seguinte, eu posso utilizar aqui o withoutMidwares, ou Midwares ou Midwares, se não for aquilo já vai dar ruim. Eu poderia passar quais Midwares você quer para ele desabilitar, ou seja, roda os testes sem esses Midwares. No caso, se eu simplesmente passar aqui vazio, ele vai desabilitar todos os Midwares, que é o que a gente precisa aqui. Vou rodar apenas este aqui para ver se ele vai passar. Vou rodar este teste aqui. Já passou, então é isso. Nas versões mais atualizadas do test, eu posso importar esta function, que está dentro de test, larval, functions, e eu poderia simplesmente importar aqui. E aqui eu simplesmente utilizaria esta function sem fazer CDs. Isto serve para tudo, tanto para o getJSON, ficar mais organizado. Praticamente eu gosto, mas assim. Depois eu teria que atualizar esta versão do test para conseguir fazer isso, mas aqui já estava ok para mim, por enquanto. Eu vou aplicar este beforeEach aqui em todos os nossos testes de end-to-end e do GraphQL, só isso e nada mais. Você quer criar um upgrade para fazer isso? Poderia. Não um upgrade, mas um arquivo para ficar

**[03:11]** todos os Midwares que é para desabilitar. Vou desabilitar isto aqui para todos. Estão passando o token de autenticação e tudo mais. Poderia fazer um teste específico para autenticação, para verificar se consegue acessar os endpoints de autenticado. Seria uma alternativa. E agora vem aqui o nosso GraphQL também. E vou desabilitar os Midwares para eles. Vou adaptar os nossos testes aqui e vamos ver. Agora eu acredito que todos vão passar. Olha só, está tudo passando. E funcionou. Então veja que a nossa dinâmica de teste está funcionando certinho. Passou todos os nossos testes e deu tudo certo aqui do jeito que a gente espera. Então agora o nosso projeto está autenticando com o QCloak e autorizando também. E os testes continuam passando. É isso aí e bora para a próxima aula, para o próximo capítulo. Valeu!

---

← [Autorização com keycloak](../m19-keycloak/f339-m19-a08-autorizacao-com-keycloak.md)
