---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Final"
aula: 7
titulo: "Testes e2e de validação"
duracao: "04:29"
status: transcrita
conteudo_id: 13647
video_id: "83ca0e62-99fb-44b0-8766-bce8e04d256a"
temas: []
---

# Testes e2e de validação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Final](f340-m14-final.md)

← [Testes e2e e criar novo registro na API](../m14-final/f340-m14-a06-testes-e2e-e-criar-novo-registro-na-api.md) · [Testes e2e e recuperar plano pelo id](../m14-final/f340-m14-a08-testes-e2e-e-recuperar-plano-pelo-id.md) →

## Transcrição

**[00:00]** Aqui o que eu posso fazer? Se eu quiser fazer um teste aqui para ver se ele está validando, eu posso. Vou fazer aqui um teste. Marked Show. É isso que eu vou fazer aqui. O que eu faço? Tem essa opção aqui do Test, Describe. A gente coloca uma lista de testes que eu vou fazer. O que eu faço? Coloca os Validations. Faço um Salback. Vamos continuar a brincadeira. E agora que eu crio nossos testes. Estão dentro desse Describe. E eu vou falar aqui. Show. Validate. Create. Plan.

**[00:45]** Maravilha. Então aqui, eu faço essa mesma Request daqui. Aqui. E aqui. Porém no Deira eu não vou passar nada. Porque eu quero que defalhe as validações. E que eu quero que o status acerte. Status. Seja de 422. Beleza? Aí eu posso até validar, inclusive, se está validando os itens. Coloca aqui os nossos testes. Olha lá. Já está validando. Aí eu posso fazer aqui. Certo? JSON.

**[01:33]** Validate Errors. Beleza? E aqui agora a gente passa os nossos Errors. Então, tem que validar para o nome. E. Description. Eu poderia, inclusive, aqui, tem mais opções. Acerte. Não sei se é isso que eu normalmente vou fazendo. Acerte. Errors. Deixa eu ver aqui. JSON. Error. Validate Errors. E, basicamente, essa estrutura aqui.

**[02:24]** Aqui mesmo. Eu posso, inclusive, validar dessa forma. Um exemplo. Aqui já era a transferência. De outro projeto que eu tenho. Eu quero validar o Name. Se eu estiver trabalhando com internacionalização. Eu posso fazer a tradução. Usar o Trans aqui. E aqui eu passo o nome do nosso atributo. Eu consigo ser mais preciso. Validar, inclusive. Olha aqui o que eu estou esperando. Ele retornou aqui. Description is required. Vou fazer o mesmo aqui para os dois. Eu estou validando, inclusive. A request foi required. Eu posso valificar o tamanho de Max. E por aí vai.

**[03:09]** Onde está o Name. Description. E dessa forma. Se um dia eu estiver para trabalhar com internacionalização. Eu posso traduzir também. O que eu espero. E o que eu tenho. Deixa eu ver se o Description é required. Request. For plan. Required is required. Perfeito. Olha a mensagem aqui. Description is required. Vou ver aqui de novo. Enfim. Vou deixar por enquanto apenas isso aqui. Já está ok. E no caso. Esse que eu estou mostrando aqui.

**[03:55]** Apenas. Para validar. Eu posso ser específico em cada um. Certo. Eu posso por exemplo. Eu quero que valido o required name. Mas o que importa para mim. É o required que informa esse valor. Para então. Informar para o meu domínio. E o meu domínio só é eventuais exceções. Está ok. E. É isso. Por enquanto eu tenho apenas o Validation do required. Depois eu vou ter o nosso Update também. Isso aí. E bora continuar.

---

← [Testes e2e e criar novo registro na API](../m14-final/f340-m14-a06-testes-e2e-e-criar-novo-registro-na-api.md) · [Testes e2e e recuperar plano pelo id](../m14-final/f340-m14-a08-testes-e2e-e-recuperar-plano-pelo-id.md) →
