---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Checkout"
aula: 6
titulo: "Implementando validateProducts"
duracao: "02:50"
status: transcrita
conteudo_id: 9107
video_id: "f84a808c-5499-4548-bb18-39edeadfa9e1"
temas: []
---

# Implementando validateProducts

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Checkout](f323-m09-checkout.md)

← [Testando validação dos produtos](../m09-checkout/f323-m09-a05-testando-validacao-dos-produtos.md) · [Testando método de verificação do produto](../m09-checkout/f323-m09-a07-testando-metodo-de-verificacao-do-produto.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora a gente tem que fazer essa implementação. Basicamente é quando a gente não passa produto, nenhum produto vai ser selecionado. Então a gente vai aqui e vamos fazer isso. O primeiro ponto que a gente tem que pensar é que tudo isso que a gente está colocando, como que eu posso dizer? Eu vou chamar isso aqui numa função privada, externa, num método privado, para não ficar pentelhando a nossa vida aqui. Então eu vou fazer o seguinte, olha só, await, dis.validateProducts, e aqui é somente input. Legal? E agora, o que eu vou fazer? Eu vou aqui no fundo e vou dar um private aqui pra gente, dessa forma, pra gente conseguir fazer a validação dos nossos queridos produtinhos.

**[00:56]** E aqui, só pra deixar tipado, ele vai receber um promise void. E aqui, pra gente fazer essa verificação, eu vou fazer o seguinte, if input.productLength, aqui no productSelected. Eu pretendo depois nessa validação verificar o stock também do cara, mas por enquanto deixa essa parada dessa forma, assim porque quanto menos a gente escrever, fica mais fácil de a gente testar lá em cima. Vamos rodar essa parada, vamos ver se vai funcionar. E falhou o nosso teste, vamos ver porque que falhou o nosso teste aqui. No productSelected, porque ele caiu no client not found.

**[01:47]** Não era pra cair no client not found. Vamos ver. Ah, porque o client aqui tá retornando no, tem que retornar true pra dizer que tem client pra dar ele pro próximo passo. Então vamos dar um run agora e agora passou essa pegada aqui. Então agora, galera, a gente já tá com dois testes extremamente importantes pra ver se tem produto e pra ver se tem cliente. Se tiver esses caras aí, ele consegue seguir pro próximo passo. O nosso próximo passo aqui, provavelmente pra testar, a gente vai ter que recuperar o produto, a gente também vai ter que criar o objeto do client, pra daí a gente processar a nossa ordem aqui no final das contas.

**[02:42]** Então o que a gente vai fazer? Eu vou tentar botar essas paradas todas pra funcionar no nosso próximo vídeo. Vamos nessa.

---

← [Testando validação dos produtos](../m09-checkout/f323-m09-a05-testando-validacao-dos-produtos.md) · [Testando método de verificação do produto](../m09-checkout/f323-m09-a07-testando-metodo-de-verificacao-do-produto.md) →
