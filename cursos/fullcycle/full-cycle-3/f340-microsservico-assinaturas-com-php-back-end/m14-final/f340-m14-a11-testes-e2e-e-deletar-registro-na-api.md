---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Final"
aula: 11
titulo: "Testes e2e e deletar registro na API"
duracao: "05:27"
status: transcrita
conteudo_id: 13651
video_id: "b2583b25-6324-4907-a24c-6ffed8e5a492"
temas: []
---

# Testes e2e e deletar registro na API

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Final](f340-m14-final.md)

← [Testes e2e e atualizar registro na API](../m14-final/f340-m14-a10-testes-e2e-e-atualizar-registro-na-api.md)

## Transcrição

**[00:00]** agora vamos para o nosso último implementação e teste. Então temos o nosso Destroy, o nosso Delete, Clamp, Cases completar aqui os Cases temos aqui o nosso Cons esse Jason aqui, o que a gente pode fazer esse responso é só para a gente relembrar aqui, o que o ZX faz ele retorna esse DeleteOutputTool, que retorna o regionDeleted com True ou False, e o que nós podemos fazer aqui eu vou retornar uma mensagem Deleted, por exemplo com esse response Deleted, que é o que ele retorna no fundo no final das contas, que é um True ou Falso, para indicar que você deletou ou não e o statusCode aqui, por padrão é um o que a gente vai fazer aqui, por padrão é um statusCode de 204, mas eu vou fazê-lo condicionado se deleted, eu pego um response de 204, que é um CTP, Deleted ou Content Content, 1.2.0.4, caso contrário, eu posso atar um BadRequest um 500, enfim, é isso

**[01:44]** veja o que é agora, ele vai deletar um plano teste True ou DeletePlano, um plano, vamos chamar o nosso DeleteRegion o responseDestroy, ele passa assim retorna um NoContent, e aqui eu verifico se o NoBankedData está faltando acerto o DatabaseMissing, se eu tivesse trabalhado com Deleted, teria como fazer também, trabalhar com a exclusão lógica e aqui eu verifico se está faltando o NoBankedData, se realmente excluiu o registro vamos rodar aqui e vamos ver perfeito, segundo teste, ele tem que separar 404, Showed, Return, 404, End vai, Delete, Plan Not Found então eu não vou criar nenhum plano aqui beleza, só que eu passo um 404 um plano fake e aqui tem que ser um Found aqui rodo aqui

**[03:24]** e pronto, então veja que os dois testes passaram certinho então quando eu passo um plano que não existe, ele retorna um 404 e quando eu passo um que existe, ele funciona certinho esse que acabou de me lembrar uma coisa também eu tenho que fazer essa mesma coisa para o nosso Update aqui Show, Apply, Update, Plan Not Found então que a rota é Update.json Update.json Update.json, aqui eu tenho que passar RI aqui eu tenho que passar os Deira também Passar um Deira vazio beleza, e aqui um Not Found esse que passou?

**[04:28]** falhou, porque? ah tá, ele passou um 402 porque eu não passei os dados, então hoje eu preciso passar os dados aqui Deira, o pico para as nossas próprias validações é, agora sim, fez uma validação bem importante também para o nosso Update e com isso a gente fechou a nossa camada de infra aqui também então a gente fechou o Controller e também todos os testes dele e agora você pode, e super recomendo, que você tendo essa mesma aplicação, use a mais, porque o que muda de um para o outro? nada, basicamente o nome, agora é copiar e colar testar, o que a gente fez aqui, vamos criar os testes e não tem nada diferente daquilo que já foi feito, então esse fica como lição de casa para você o que está feito, está entregue, o que o projeto pediu um grande abraço e valeu, até mais

---

← [Testes e2e e atualizar registro na API](../m14-final/f340-m14-a10-testes-e2e-e-atualizar-registro-na-api.md)
