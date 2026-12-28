---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Validação do Domínio"
aula: 5
titulo: "Customizando a quantidade de caracteres de excessão do domain validator"
duracao: "05:00"
status: transcrita
conteudo_id: 12773
video_id: "369a2c64-19e6-4a84-a1ea-872159f495f5"
temas: []
---

# Customizando a quantidade de caracteres de excessão do domain validator

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Validação do Domínio](f340-m05-validacao-do-dominio.md)

← [Customizando a quantidade de caracteres de excessão do domain validator](../m05-validacao-do-dominio/f340-m05-a04-customizando-a-quantidade-de-caracteres-de.md) · [Customizando a quantidade de mínima de caracteres](../m05-validacao-do-dominio/f340-m05-a06-customizando-a-quantidade-de-minima-de-caracteres.md) →

## Transcrição

**[00:00]** Continuando, agora o que a gente vai fazer? Nós vamos validar essa opção aqui só que nós vamos definir a quantidade máxima de caracteres, onde a gente mesmo vai definir essa quantidade máxima. Então aqui ó, m6trim, quantidade máxima de caracteres, e aqui eu ainda especifico com width, custom, no caso size, ou length. Perfeito. Então aqui ó, eu vou ter um segundo parâmetro, chamado, por exemplo, proporção dos parâmetros length, vou deixar com um valor agora de 2, 2 caracteres, pode ser apenas 2. E agora aqui no value, eu vou passar um total de 3 caracteres, nem precisar de um fixer para isso, vou passar aqui ó, a, b, c, d, e pronto. Isso que já extrapolou a nossa quantidade, e aqui no nosso erro, não pode ser mais 2, 5, 5, agora tem que ser 2. Beleza, então a gente já está validando duas coisas, inclusive a nossa reception aqui. Então aqui vamos no nosso length, então tem que criar o nosso int length, opa, length, com um valor de 2, 5, 5, aí eu já passo esse valor de 2, 5, 5 aqui ó, aqui, na nossa message. Beleza, eu tenho que passar para aspas duplas, pronto, e aqui agora eu passo o nosso length, que

**[01:47]** não é mais um valor fixo, mas é um valor que pode ser personalizado. Então veja que a gente vai fazendo a refatoração, com o teste garantindo que continua funcionando. Então isso aqui tem que passar, vamos usar um teste primeiramente fácil de passar, depois falhar, beleza, agora aqui eu passo com 2 caracteres, aqui eu vou deixar com maior do que o nosso length, se não maior é igual, não ia falhar ali. Tem que falhar, aliás tem que continuar passando, não falhou porque está certo, está certo. Eu defini 2 e passei com 2 caracteres. Então essa quantidade foi maior do que 2, que é o valor que a gente passou, beleza, deixa eu ver se foi a Ception mesmo, maravilha, então se eu passo com ABCD aí já funciona certinho. Passou bonitinho, beleza. E para finalizar este teste aqui em específico, agora a gente vai passar também um withCustomMessageError, que é o mesmo caso que a gente fez ali em cima. Então o que eu vou pegar aqui, vou botar esse parâmetro aqui também, CeptionMessage, vou colocar aqui, need be less, beleza, vou deixar aqui um valor de 4, vou passar aqui um total de 5 caracteres para falhar, e com essa mensagem

**[03:28]** aqui personalizada, e a mensagem no caso, por hora eu vou deixar falhar, e vamos lá colocar o nosso parâmetro aqui, igual a gente fez aqui em cima. Nós temos um String, que vai ter um valor de FULL, aí eu posso passar o valor de FULL ou deixar ela como NULL aqui, no caso como a gente já está passando o valor de FULL antes, então eu tenho que passar aqui também como valor de FULL, um String, e aqui eu passo essa mensagem como valor de FULL, ou assim, ver se assim vai dar certo. Dá certo também, agora o que eu vou verificar simplesmente, se a nossa String CeptionMessage é diferente de NULL, eu passo ela, se não tiver, eu passo a nossa mensagem de FULL.

**[04:25]** Isso aqui tem que falhar por conta da mensagem, porque a mensagem que a gente está validando ali está diferente, então veja, retorno essa mensagem, então veja que está retornando a mensagem certinha, e a gente está validando essa mensagem aqui. Agora aqui, eu posso pegar a nossa CustomMessage e deixar passar, porque já funcionou certinho. Perfeito. Volto aqui de novo, e tem que passar. Então com isso a gente fez todas as valorações para a quantidade máxima de caracters. É isso aí, e bora continuar.

---

← [Customizando a quantidade de caracteres de excessão do domain validator](../m05-validacao-do-dominio/f340-m05-a04-customizando-a-quantidade-de-caracteres-de.md) · [Customizando a quantidade de mínima de caracteres](../m05-validacao-do-dominio/f340-m05-a06-customizando-a-quantidade-de-minima-de-caracteres.md) →
