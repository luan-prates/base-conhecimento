---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Domain category"
aula: 10
titulo: "Tdd e domain validation com quantidade mínima de caracteres"
duracao: "04:56"
status: transcrita
conteudo_id: 10818
video_id: "1b8f9635-4d04-42c0-aa65-b1a70470c585"
temas: []
---

# Tdd e domain validation com quantidade mínima de caracteres

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Domain category](f339-m05-domain-category.md)

← [Tdd e domain validation com quantidade máxima de caracteres](../m05-domain-category/f339-m05-a09-tdd-e-domain-validation-com-quantidade-maxima-de.md) · [Tdd e domain validation com validação de string](../m05-domain-category/f339-m05-a11-tdd-e-domain-validation-com-validacao-de-string.md) →

## Transcrição

**[00:00]** Continuando, o que a gente tem que fazer agora? criar também uma validação para, por exemplo, o valor mínimo então vai ser bem semelhante ao que a gente já fez então a primeira coisa que eu vou fazer aqui é eu vou pegar todos esses que a gente fez do max vou copiar eles aqui não recomendo isso porque a chance de a gente errar é maior CTRL B fechar aqui e vamos testar aqui agora o mínimo, então show Spring and min é total min quantidade de caracteres beleza deixa eu mudar as descrições porque se tiver um teste com a mesma descrição o teste aqui ele não aceita não tem que aceitar mesmo se tivesse exceção qual seria?

**[00:54]** que não precisa gerar isso também não então aqui vamos testar o primeiro cenário onde vamos ter um método chamado min length ou seja, a quantidade de caracteres no primeiro cenário eu vou passar o nosso value com um total aqui de 2 caracteres A e B nesse caso aqui eu quero que eles tornem o domínio validation, exception beleza, também é porque o método não existe e a mensagem eu vou mudar também the value must be at list aqui o passo total de caracteres então deixa eu ver acho que começou legal a quantidade mínima de full que eu vou deixar vai ser por exemplo 3 caracteres tem que ter no mínimo 3 caracteres precisa ser no mínimo 3 caracteres nesse segundo caso aqui a gente está testando a customização eu vou passar 5 caracteres e nesse último cenário aqui vou testar nossa custom validation legal aqui tem que ser pelo menos 3 aqui também vai falhar porque eu espero que seja no mínimo 2 eu estou passando 3 e esse último aqui eu vou testar uma custom message eu posso passar aqui uma A e B agora vai falhar também

**[02:36]** vou mudar aqui o número dos métodos para chamar o método correto beleza agora vamos lá no nosso domain validation posso duplicar esse cara aqui com base no teste agora a gente consegue fazer tudo o que tem que ser feito definir o nome do método o nome do nosso parâmetro que é value está ok, length nosso teste garante que o nome dos parâmetros tem que ser esse agora eu vou fazer menor ou igual tem que ser menor ou igual vai lançar uma custom message e a mensagem aqui agora é personalizada não personalizada, ela é diferente e aqui eu passo o nosso length perfeito será que passa de primeira?

**[03:36]** vamos acompanhar de novo composer teste, olha só falhou veja que falhou os dois primeiros aqui ele mostra bem detalhadamente porque falhou, é importante a gente ler para entender falhou no caso da mensagem 255 o valor é 255 sendo o valor de full no caso ia ser 3 agora acho que já passa bonito olha só, agora só tem um falhando com custom size custom size vamos ver por que provavelmente não estourou a exception é isso esse segundo aqui falhou a quantidade mínima tem que ser 3 a quantidade mínima tem que ser 2 eu passei 3 caracteres a quantidade mínima tem que ser 5 55 agora sim rodei e passou agora temos uma validação para valores únicos também e tudo testado fizemos um cobertor bem interessante ficam bem legais esses testes é isso ai, bora para a próxima aula

---

← [Tdd e domain validation com quantidade máxima de caracteres](../m05-domain-category/f339-m05-a09-tdd-e-domain-validation-com-quantidade-maxima-de.md) · [Tdd e domain validation com validação de string](../m05-domain-category/f339-m05-a11-tdd-e-domain-validation-com-validacao-de-string.md) →
