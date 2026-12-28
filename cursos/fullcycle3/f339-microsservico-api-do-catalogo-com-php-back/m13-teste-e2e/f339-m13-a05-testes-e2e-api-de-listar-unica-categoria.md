---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Teste E2E"
aula: 5
titulo: "Testes e2e api de listar única categoria"
duracao: "06:02"
status: transcrita
conteudo_id: 11406
video_id: "2c36676d-95d2-4d29-8531-af72380c5545"
temas: []
---

# Testes e2e api de listar única categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Teste E2E](f339-m13-teste-e2e.md)

← [Testes e2e api de listar categorias](../m13-teste-e2e/f339-m13-a04-testes-e2e-api-de-listar-categorias.md) · [Testes e2e api de categoria nao encontrada](../m13-teste-e2e/f339-m13-a06-testes-e2e-api-de-categoria-nao-encontrada.md) →

## Transcrição

**[00:00]** Agora, nessa próxima verificação que a gente vai fazer, nosso próximo teste de end-to-end, nós vamos justamente agora listar uma única categoria e fazer os testes, inclusive, validação da estrutura e etc. Então, vamos lá. Eu posso duplicar isso daqui, sem problema algum, vou dar um nome diferente, então a gente vai dar categoria API end-to-end, list, single, category. Perfeito. O nosso endpoint aqui agora é barra-categories e aqui a gente passa o id da categoria. Como que eu passo o id da categoria? A gente tem aqui o nosso dump, nosso dump de testes, posso vir aqui no nosso arquivo, eu sei que vou ter uma categoria com esse id aqui, então pego o id, perfeito, e aqui eu passo o valor, estou listando uma categoria que realmente existe, então ele vai bater lá no elasticsearch, tendo esse dado, vai retornar isso pra gente.

**[00:52]** Então, aqui eu espero que o acerto seja ok, vou verificar pelo status, como eu já disse, a gente já mostrou essa dinâmica, não precisa retornar a quantidade, se aqui você quiser usar um response dump só pra ver o que ele retorna, pra gente conseguir fazer o teste baseado nesse dump, essa estrutura aqui vai dar um erro, porque essa aqui não é estrutura, vamos só remover aqui por enquanto, beleza, e vamos rodar isso daqui. Está passando, porque a estrutura está mais ou menos ok, e vamos ver o que ele retorna, a estrutura é um data, id, name, e por aí vai, vamos lá. Poderia verificar, inclusive, se os valores estão batendo, se ele está retornando a categoria com os valores corretos, seria uma alternativa. O que ele tem de data, ele tem que ter essa estrutura aqui, e não retorna um array de itens, mas ele retorna essa estrutura direto.

**[01:44]** Vamos simplesmente passar aqui. Roda aqui, está passando bonitinho. Vou deixar esse dump aqui por enquanto, porque agora a gente pode verificar, inclusive, os valores. Eu passo aqui, a seção diz assim também, expect, e o que é esperado? Eu passo o nosso response, aí eu posso pegar aqui dentro de response data, dentro de data a gente tem, vamos ver o que eu tenho aqui, um id. Se eu ficar retornando um id correto, eu faço aqui, se o b precisa ser igual, e o id que eu quero é esse daqui.

**[02:32]** Porque certeza ele realmente retornou o item correto. Vamos rodar aqui. Olha, falhou, vamos ver por que. Acho que na realidade a forma como eu peguei aqui, o nosso data, o response diz um data, deixa eu ver aqui. Vamos debugar isso aqui, a gente pode dar um dd, tanto faz. Estou dentro do lar, vamos postar um dd. Vamos analisar essa estrutura que a gente tem aqui. Vamos ver aqui.

**[03:19]** Tem aqui o nosso response. Aí nós temos esses dados originais. E a gente tem aqui o nosso sitio de saída. Deixa eu ver então se eu pegar um array com deira. Dá certo? Dá erro? Nós temos o deira, agora sim. Agora eu consigo pegar o id. E aqui eu pego o id. Beleza, então assim que eu pego os dados. Aqui de novo, está passando. Agora eu vou verificar o name.

**[04:05]** Qual é o nome que tem retornado, deixa eu pegar aqui o nosso dump. Então eu peguei o dump. Aqui eu acho o name. Então a gente está trabalhando com qual registro aqui, só para mim não confundir. Não ctrl F aqui. A gente está com esse. Então todas as informações a gente está lidando com esse carinha aqui. O nome tem que ser este daqui. Roda aqui, está passando. Aí a gente pode ir até pegando os dados aqui certinho. Description. Descripcion. Maravilha.

**[05:01]** Aqui a gente pega o executive. Aqui tem que ser true. Perfeito. E por último a nossa data. Lembrando que eu estou pegando os dados aqui, mas o ideal mesmo é pegar aquilo no nosso dump do Elasticsearch. Daqui. Aqui eu pego o nosso create.net. Só para validar. Roda aqui, está passando tudo bonitinho. Agora vou remover esse dump que a gente fez aqui. E todos os nossos testes estão ok. Vamos salvar daqui de novo.

**[05:46]** Perfeito. Então está passando certinho. A gente inclusive validou a estrutura. E especialmente a gente validou os dados retornados. Verificacionalmente retornamos os dados conforme estão no Elasticsearch. Para verificar se não teve nenhuma alteração nesse ciclo aí. Ou seja, nesse processo.

---

← [Testes e2e api de listar categorias](../m13-teste-e2e/f339-m13-a04-testes-e2e-api-de-listar-categorias.md) · [Testes e2e api de categoria nao encontrada](../m13-teste-e2e/f339-m13-a06-testes-e2e-api-de-categoria-nao-encontrada.md) →
