---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Domain category"
aula: 11
titulo: "Tdd e domain validation com validação de string"
duracao: "09:48"
status: transcrita
conteudo_id: 10819
video_id: "44eca8b0-06f3-4a39-92ac-e8ba17b02e11"
temas: []
---

# Tdd e domain validation com validação de string

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Domain category](f339-m05-domain-category.md)

← [Tdd e domain validation com quantidade mínima de caracteres](../m05-domain-category/f339-m05-a10-tdd-e-domain-validation-com-quantidade-minima-de.md) · [Tdd e validar a entidade](../m05-domain-category/f339-m05-a12-tdd-e-validar-a-entidade.md) →

## Transcrição

**[00:00]** Agora a gente vai fazer uma validação que é bem importante e aí pode te dar margem para fazer outras validações, acho que eu vou encerrar aqui nessas, que por enquanto para o que a gente precisa, pelo menos para a entidade e a categoria, já vai atender bem. Porque pensei no cenário, a gente tem ali a descrição da nossa entidade, vou abri-la aqui para mostrar o problema. Nós temos a nossa entidade aqui, categoria, nós temos a descrição, a descrição pode ser NULL, não é um campo obrigatório, mas se preencher essa descrição, eu quero que por exemplo a quantidade máxima seja 255, seja 1000 caracteres, enfim, você define. Então pense nesse cenário, a gente tem um outro cenário agora, que o valor pode ser NULL e tem que ter uma quantidade máxima, então vamos criar uma validação para isso.

**[00:46]** Vamos ver aqui o nosso teste primeiro, então vamos criar um novo teste, eu vou copiar aqui o teste primeiro, então, qual que é o cenário, NULL, então o valor pode ser NULL, MAX, vou aproveitar a quantidade máxima de caracteres, beleza, vamos criar esse cara, STR, NULL, MAX, ou RMAX LENGTH, vou passar com o nosso parâmetro, então se eu passo NULL, ele tem que aceitar, então já não tem que dar erro, se eu passar NULL, ele tem que funcionar, aí nesse caso eu não teria que usar um exception, só para não ficar sem validação, é preciso fazer um EXPECT, TRUE, SUBIR, TRUE, só para não ficar sem validação, não fica cheiando em validação, então esse aqui tem que funcionar, vamos criar esse método aqui, no nosso domenio validation, para fazer passar, vamos aqui, SEC, NULL, MAX LENGTH, ele é estático, então

**[02:32]** nosso parâmetro tem que ser do tipo STRING, com nome de VALUE, e ele pode ser NULL, então se o valor for NULL, SE INT, vou sempre utilizar o INT para não verificar o IS NULL, porque o INT para mim faz mais sentido, então se isso aqui for NULL, só vou instalar um EXCEPT, se o valor for diferente de NULL, ou NULL, então se o valor for diferente de NULL, se for NULL, passa, se não for, aí eu vou pegar agora a quantidade de caracteres, vou utilizar o INT LENGTH novamente, então INT LENGTH, vou verificar o valor default de 255, lembrando que a gente pode personalizar, beleza, então agora vou verificar, SE STR LENGTH, no caso VALUE, por maior que LENGTH, ou seja, se o valor for NULL, E, o valor for NULL, não entra aqui, agora se o valor for diferente de NULL, e preencheu alguma coisa, se preencheu, precisa ter essa quantidade máxima de caracteres, se passar, aí eu vou instalar um EXCEPTION, vou instalar um EXCEPTION com a nossa CUSTOM MESSAGE, eu criei essa CUSTOM MESSAGE também, a gente tem que testar esse cenário, STRING CUSTOM MESSAGE, recebe NULL, então beleza,

**[04:17]** teste criado, implementação criada, se eu ver que roda, passou, porque atendeu, passou o valor NULL, agora, nesse segundo teste, EXCEPTION IF VALUE, not NULL ou seja, agora eu vou passar uma quantidade mais NULL, beleza, agora eu vou passar um valor, pegar o nosso FAKER, para gerar esse valor aqui, porque agora eu vou passar 300 caracteres, e ele precisa instalar um EXCEPTION para mim, pegar aqui, pegar aqui do nosso, MAX, EXCEPTION, para que a mensagem de erro é a mesma, aqui, se eu estou passando agora 300 caracteres, se eu passo NULL, passou, se eu passo 300 caracteres, ele tem que instalar uma mensagem, falando que a quantidade não pode ser mais que 255, que é o valor de foco que eu defini lá,

**[06:02]** e já tem que passar também, opa, não passou, DO NOT ENTER, o teste não passou, tá certo, o teste falhou, tá certo, agora a mensagem, DO NOT ENTER, não, mas não foi isso que eu testei, EXCEPTION, ok, vamos ver o que está passando aqui, aqui a minha mensagem foi errada, eu peguei do lugar errado, vou pegar aqui, deste, do MAX LENGTH, aqui, aí, essa é a importância do teste, isso aqui provavelmente passaria, e ia para a produção, sem dúvidas, vou fazer aqui de novo, e, passou, maravilha, o legal é que, se eu rodar aqui o COVER EYE, se você quiser rodar aqui o COVER EYE só para ver, a cobertura de teste, vai ver aqui e vai falar, olha, você testou esse método, está ok, mas perceba que eu não testei todos os cenários possíveis desse método ainda, a gente testou primeiro o cenário, legal, testamos o primeiro cenário, e agora vou testar o segundo cenário, onde vai ter tudo isso aqui, ENTER, CUSTOM LENGTH, vou testar o CUSTOM LENGTH, vou falar aqui, nesse velho, vou passar pelo menos um, ABC,

**[07:46]** eu vou falar aqui o LENGTH, ou seja, a quantidade máxima, vai ser 2 selectors, e eu estou passando 3, então tem 10 sections, aqui a quantidade, eu vou testar inclusive a validação, a mensagem, vamos testar, veja que passou também, maravilha, no próximo cenário agora, eu vou testar a nossa CUSTOM MESSAGE, vou deixar aqui o LENGTH, para não ter que gerar de novo, a sentença, só que eu vou testar a nossa CUSTOM MESSAGE, CUSTOM MESSAGE, ERROR, então a nossa mensagem de erro tem que ser essa customizada, roda aqui de novo, opa, falhou bonito, e vamos ver porque, porque eu deixei o mesmo, CUSTOM MESSAGE, ERROR, é importante familiarizar com essa mensagem aqui também, beleza, veja que passou certinho, o nome ficou bem grandinho aqui, mas é interessante o nome ser bem claro do que ele está fazendo, eu personalmente prefiro esses nomes de testes maiores, do que nomes simples, que você não sabe o que está fazendo, tem que ler o código para tentar entender o que ele está descrevendo, desse jeito aqui eu acho que fica muito mais claro, então, a gente testou um outro cenário, e agora, fica aí também como desafio, é criar esse mesmo teste, só que para Min, vamos criar ele com a opção de Min Length, onde o valor pode ser NULL, mas o informado tem a quantidade mínima de caracteres, e você pode criar um terceiro método também, onde você vai ter

**[09:26]** a quantidade máxima e mínima, aí a gente poderia saber que é um Min Length e um Max Length, aí você verificaria se a quantidade de caracteres ela depende de NULL, e se ela bate naquele intervalo ali, naquele range do Max e o Min, então fica aí alguns desafios bem legais, mas por hora, para as nossas validações que eu vou precisar para a nossa entidade e categoria, então ok, é o que a gente precisa dizer por enquanto, é isso aí, e bora para a nossa próxima aula.

---

← [Tdd e domain validation com quantidade mínima de caracteres](../m05-domain-category/f339-m05-a10-tdd-e-domain-validation-com-quantidade-minima-de.md) · [Tdd e validar a entidade](../m05-domain-category/f339-m05-a12-tdd-e-validar-a-entidade.md) →
