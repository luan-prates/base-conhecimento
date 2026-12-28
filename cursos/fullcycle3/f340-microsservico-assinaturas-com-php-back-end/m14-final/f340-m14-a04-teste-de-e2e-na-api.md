---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Final"
aula: 4
titulo: "Teste de e2e na API"
duracao: "06:27"
status: transcrita
conteudo_id: 13644
video_id: "e0b51768-245d-4d86-9068-ff0be3e16f60"
temas: []
---

# Teste de e2e na API

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Final](f340-m14-final.md)

← [Criando a API](../m14-final/f340-m14-a03-criando-a-api.md) · [Fazendo mais testes e2e](../m14-final/f340-m14-a05-fazendo-mais-testes-e2e.md) →

## Transcrição

**[00:00]** então agora nós vamos para o nosso teste de end-to-end e pra ser sincero é o teste mais fácil de fazer e mais divertido também então vou gerar aqui um novo teste PHP make test esse teste vai ficar dentro de automaticamente identity feature eu vou colocar dentro de API pra gente criar aqui um teste end-to-end não precisa nomear aqui um teste end-to-end, não faz sentido vou chamar de plan API, eu gosto de colocar API, embora está dentro de API vamos saber que esse teste insere no API teste não precisa falar que a stack de teste é o test e ele já entende de novo vou botar um e action make, dois pontos teste vai ficar dentro de API nome de plan API, teste teste foi criado, sucesso vai fodar só ele, tem nossos atalhos que bonitinho vamos começar a brincadeira então vou falar aqui, show get all plans deve retornar todos os planos com dados vazios, então depois porque a gente não tem nenhum plano cadastrado ainda no banco então eu vou fazer uma reacção, podia fazer um disget mas praticamente eu prefiro fazer assim, um get JSON ou pode também fazer disget JSON mas praticamente eu prefiro pegar a função dessa forma show rl barra API plans

**[01:41]** certo aqui eu vou verificar se o status é ok aqui em data, vou verificar se ele retorna a estrutura se está vazio o total que a gente teria dentro de meta e depois a gente pode validar isso mas por hora esse aqui já está ok pra mim eu consigo fazer a set JSON JSON structure eu gosto desse aqui, que eu valido a estrutura que me retornou aí eu posso verificar se retornou um mera aqui é sempre importante também, você validar que sem dados está tudo ok vou fazer esse teste aqui está passando está ok aqui dentro de meta a gente pode validar a estrutura verificar se está retornando o total for space, for space tem mais parâmetros aqui porque eu preciso vou dar aqui pra ver passou se quiser fazer um teste pra falhar posso colocar aqui um data o MySQL não fala bastante sobre isso, se você fizer um teste que falhe olha aí, falhou perfeito aqui ó, normalmente o que eu faço eu particularmente prefiro fazer assim, o route e passo o nome da rota então plans.index aqui pronto então a gente conseguiu validar se está retornando os dados ou não, agora o que a gente vai fazer?

**[03:10]** eu vou duplicar este teste certo só que agora eu vou trazer com dados é importante que cada teste tenha seu próprio nome o status tem que ser ok eu posso colocar status, eu também podia fazer assim assert status eu passaria aqui o status certo então eu vou deixar com assert ok e aqui eu vou deixar com esse 200 só pra mostrar as diferenças então o que fica aqui então o que eu vou fazer agora a gente já tem o nosso plan vector certo então eu vou utilizar este cara para criar alguns planos plan vou criar direto o nosso model plan vector vou criar 10 registros aí você poderia validar a paginação tem uma infinidade de testes que você pode fazer então eu vou criar 10 agora aqui eu vou validar a estrutura aqui dentro coloco um asterisco, como vai retornar vários itens eu verifico se retornou o ID, o name e a description beleza provavelmente vai dar um errinho ali, mas a gente já valida isso e o que eu vou validar também?

**[04:30]** vou validar a quantidade de itens retornou então assert JSON count tem que retornar 10 dentro de data ok vou dar os testes já quebrou aqui retornou um erro 500 quando retorna 500 o que é legal fazer tem um arquivo de log aqui do Larvan dentro de charge logs pode limpar ele volta os testes para gerar este log para mim os logs do erro o que facilita bastante aqui ele fala exatamente onde está o erro fiz um resource definido o método o array como a gente trabalha com um eu retornei no caso ali um detail de saída que é um objeto no nosso controller eu estou passando os dados dessa forma e se eu pego o meu plain resource a gente não mudou nada nele aqui é o erro aqui é o ponto o que eu tenho que fazer id, name e description e o meta ele vai passar automaticamente a partir do toArray ou seja adicionar o que a gente passou primeiro aqui para atender o contrato da API vou limpar o log aqui de novo

**[06:10]** para ver se vai gerar algum erro passou, perfeito atendeu toda a nossa estrutura com tudo o que funcionou se você quiser testar a compaginação tem infinidade de testes que você pode fazer o que eu preciso é isso bora continuar

---

← [Criando a API](../m14-final/f340-m14-a03-criando-a-api.md) · [Fazendo mais testes e2e](../m14-final/f340-m14-a05-fazendo-mais-testes-e2e.md) →
