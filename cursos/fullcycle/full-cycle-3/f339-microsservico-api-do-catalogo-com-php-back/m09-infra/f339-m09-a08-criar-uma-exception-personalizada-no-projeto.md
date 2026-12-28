---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Infra"
aula: 8
titulo: "Criar uma exception personalizada no projeto entitynotfound"
duracao: "02:25"
status: transcrita
conteudo_id: 11149
video_id: "5a162cb4-87ae-4fa0-ac11-ecf665f5360f"
temas: []
---

# Criar uma exception personalizada no projeto entitynotfound

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Infra](f339-m09-infra.md)

← [Implementar o método findone do repositório de categoria](../m09-infra/f339-m09-a07-implementar-o-metodo-findone-do-repositorio-de.md) · [Corrigir configurações do pestphp](../m09-infra/f339-m09-a09-corrigir-configuracoes-do-pestphp.md) →

## Transcrição

**[00:00]** Um ponto interessante desse caso aqui é o não simplesmente ser um exception qualquer, mas um exception específico, ou seja, um de EntityNotFound. Então como que eu faço isso, já que eu posso aproveitar ele em vários lugares? Então no link dentro de source, dentro de core, temos aqui dentro de work, temos aqui nossa pastinha de exceptions, nós já temos um exception aqui, chamada EntityValidateException, então ctrl-shift-s, eu vou chamar ele de EntityNotFoundException, atualizo aqui, beleza? Bom, a gente agora até tem uma classe específica de erro para personalizar, e quando eu encontrar aqui, agora eu vou instalar uma exception chamada EntityNotFoundException, vou importar esse cara, importou ele para mim, beleza?

**[00:55]** Faço a nossa mensagem, aí eu poderia, se eu quiser, personalizar ainda mais esse cara, é aqui que eu vou passar o ID, para falar qual foi o ID que não encontrou. Ok, vamos agora vir aqui e passar o ID inválido, EntityNotFound, vamos ver por que não mostrou o ID, o ID está certo, vamos ver se o replace está em algum lugar, eu só vou dar um daibê nesse ID, realmente ele está vazio, porque realmente é vazio o que eu passei, certo?

**[01:50]** Aqui, se eu passo um ID, por exemplo, EntityNotFound vai se tornar nossa exception personalizada, eu consigo agora reaproveitar essa exception e depois, obviamente, interceptar ela no nosso handler, ou seja, depois já vem aqui no handler, vem a nossa exception, nesse handler aqui, e a gente intercepta todas as excepções personalizadas, e eu mudo o status code e faço o que quiser que seja feito, ou seja, dá um 404, enfim, está funcionando, a gente trocou uma exception personalizada de NotFoundEntity, é isso aí e bora para a nossa próxima aula.

---

← [Implementar o método findone do repositório de categoria](../m09-infra/f339-m09-a07-implementar-o-metodo-findone-do-repositorio-de.md) · [Corrigir configurações do pestphp](../m09-infra/f339-m09-a09-corrigir-configuracoes-do-pestphp.md) →
