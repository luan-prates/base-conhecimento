---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Agregado de genres"
aula: 7
titulo: "Explicação sobre relacionamento entre agregados de categoria e gênero"
duracao: "02:03"
status: transcrita
conteudo_id: 7933
video_id: "a6d9155b-f3e0-4645-b855-4f76c000ea70"
temas: []
---

# Explicação sobre relacionamento entre agregados de categoria e gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Agregado de genres](f338-m10-agregado-de-genres.md)

← [TDD e exceptions na entidade de gênero](../m10-agregado-de-genres/f338-m10-a06-tdd-e-exceptions-na-entidade-de-genero.md) · [TDD e adicionar categoria ao gênero](../m10-agregado-de-genres/f338-m10-a08-tdd-e-adicionar-categoria-ao-genero.md) →

## Transcrição

**[00:00]** Agora eu preciso trazer uma reflexão extremamente importante em relação dos nossos dois agregados de categoria e de gênero. A gente tem dois agregados até o momento. Nosso agregado de categoria, que é a nossa entidade de categoria, que é um agregado em si, ela tem, por exemplo, um objeto de valor, até aí tudo ok. Um objeto de valor é o id, e o mesmo vale também para o nosso de gênero. Ele também tem um objeto de valor que é o id. Poderia ter outros, mas não foi o caso no nosso sistema até então. E qual é a relação dos dois? Agora a gente vai relacionar gênero com categorias. Vamos pensar em questão de importância. Imagina a gente estivesse trabalhando com um sistema que tivesse ordens. Ordem de pedido, uma compra, enfim. Nesse caso de ordens, para mim ter, por exemplo, uma ordem, eu precisaria ter os itens, que são os produtos que produzem essa ordem.

**[00:48]** Então, por exemplo, a gente não pode ter uma ordem sem ter os produtos. Logo, quando a gente tem, por exemplo, uma entidade que representa a ordem no nosso sistema, eu teria que ter os produtos dentro dela, o próprio produto em si, ou seja, a própria entidade. No nosso caso aqui, na relação de gênero e categoria, eu vou relacionar os dois. Mas, por exemplo, um gênero existir, ele precisa da categoria existir? Não. A categoria existir precisa do gênero existir? Também não. Então, logo, para mim relacionar nosso gênero com categoria, o que é que eu faço? Eu simplesmente pego o id da categoria e armazeno ele no nosso gênero. Só isso. Então, como a relação não é estritamente importante, ou seja, um pode existir sem a existência do outro, então é assim que se relacionar.

**[01:37]** Eu apenas coloco a referência, qual que é a referência da categoria, de algo que é único dela, o id. Ou seja, toda a nossa entidade tem um id, que é um id, que é um objeto de valor único no nosso sistema. Então, eu pego simplesmente essa referência, que é o id da categoria, e armazeno essa referência no nosso gênero. É exatamente isso que a gente vai fazer a partir de agora. Então é isso aí, e bora ver na prática como isso vai funcionar.

---

← [TDD e exceptions na entidade de gênero](../m10-agregado-de-genres/f338-m10-a06-tdd-e-exceptions-na-entidade-de-genero.md) · [TDD e adicionar categoria ao gênero](../m10-agregado-de-genres/f338-m10-a08-tdd-e-adicionar-categoria-ao-genero.md) →
