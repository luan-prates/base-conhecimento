---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Testes e2e de cast member"
aula: 3
titulo: "Testes e2e da listagem de castmember"
duracao: "07:01"
status: transcrita
conteudo_id: 9287
video_id: "b063504e-0d54-433c-9c2a-98175583a0d2"
temas: []
---

# Testes e2e da listagem de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Testes e2e de cast member](f330-m21-testes-e2e-de-cast-member.md)

← [Testes e2e dos cenários de erro da criação de castmember](../m21-testes-e2e-de-cast-member/f330-m21-a02-testes-e2e-dos-cenarios-de-erro-da-criacao-de.md) · [Testes e2e de get de castmember por id](../m21-testes-e2e-de-cast-member/f330-m21-a04-testes-e2e-de-get-de-castmember-por-id.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai fazer os cenários end-to-end da listagem de Cast Members. Então, bora lá! Vamos criar aqui um public void e aí já o nosso método indicar As a catalog admin, I should be able to navigate through all members. Ok, então vamos colocar aqui como um testezinho e vamos começar a fazer o nosso teste. Esses dois caras eles são padrão, então vamos garantir que não tem nenhum side effect, vamos garantir que não tem ninguém aqui. E aí vamos usar o given a cast member, então Vin Diesel, Hector, deixa eu ver só o que ele está falando aqui. Ah tá, temos que lançar a exceção. Vamos criar três, três já é o suficiente, então Vin Diesel, Hector, Quentin Tarantino, e ele é diretor, e aí vamos precisar do Jason Momoa também, o grande ator aí. Beleza, agora a gente vai precisar do list cast members, e esse cara a gente não tem, então a gente vai precisar trazer também aqui agora os lists, vamos trazer os três para cá, só que em vez de categorias a gente vai chamar de list cast

**[01:44]** members. Show de bola, e aí é claro, vou ter que mudar aqui a URL do último que é members. Bacana, então list cast members, a gente vai passar primeiro página 0 e por página 1, e a gente vai verificar, então unexpected status is ok, unexpected, deixa eu pôr a ponta e vírgula para baixo, porque a gente vai precisar de vários desses aqui de json path para um caminho específico, e equal to um valor específico, então a gente vai precisar de 1, que é do currentPage, perPage, totalItems e o nome do item que retornou, então bora lá. CurrentPage, o valor é 0, perPage o valor é 1, total, o valor é 3, porque a gente tem 3 criados. Items, items que retornou has size 1, e items 0.name é o primeiro deles, o json momoa, na ordem alfabética aí. Bacana, então paginamos pela primeira vez, vamos para a segunda página, para a terceira página e para a quarta página, então página 0 é a primeira, página 1, página 2, página 3. Página 1, currentPage vai ser

**[03:26]** 1, perPage vai continuar 1, total 3, itens 1, e aí quem retornou é o Quentin Tarantino. Página 2, então currentPage 2, perPage 1, total 3, itens 1, e quem retornou é o Vin Diesel. E página 3, currentPage 3, perPage 1, total 3, hasItems 0. Então na última página não tem ninguém, porque a gente só criou 3, então ali não pode ter ninguém. Beleza, então esse foi o primeiro teste onde a gente navega, testa a paginação. Agora a gente vai para um segundo teste, que é testar a busca, então as I Catalogued Me, I should be able to search through all members, então vamos cadastrar aqui os 3 de novo, e aí aqui a gente nem precisa de tudo isso, a gente precisa de apenas 1, e aí a gente vai buscar aqui na página 0, perPage 1, e a busca, vamos buscar por Vin, então Vin Diesel, esse cara tem que retornar aqui. Beleza, então currentPage 0, perPage 1, total 1, itens 1, e o item que retornou é igual ao Vin Diesel, já que a gente buscou por Vin. Bacana. Próximo teste então, agora a gente vai testar a ordenação, então as I Catalogued Me, I should be able

**[05:09]** to search all members by name desk. Beleza, então Vin Diesel, Quentin Tarantino, Jason Momoa, agora a gente vai usar aqui, page 0, perPage 3, vamos trazer todos, search vazio, não quero buscar por ninguém, e aí eu quero a ordenação por name e por direção desk. Então vai ser ok, currentPage 0, perPage 3, total 3, rest sizes 3, o primeiro vai ser 1, o segundo, o terceiro, então 0, 1, 2. Na ordenação por nome desk, o primeiro é o Vin Diesel, o segundo é o Quentin Tarantino, e o terceiro é o Jason Momoa. Aí, excelente.

**[06:12]** Fizemos aqui 3 testezinhos, então navegando, testando a paginação, testando a busca e testando também a ordenação, que é basicamente o que a gente tem aí pra listagem de cast members. Então vamos rodar aqui os nossos testes, esperar que todos passem com sucesso. Testezinhos end to end. Opa, começamos a brincadeira e é isso aí. Então todos os testes passaram com sucesso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes e2e dos cenários de erro da criação de castmember](../m21-testes-e2e-de-cast-member/f330-m21-a02-testes-e2e-dos-cenarios-de-erro-da-criacao-de.md) · [Testes e2e de get de castmember por id](../m21-testes-e2e-de-cast-member/f330-m21-a04-testes-e2e-de-get-de-castmember-por-id.md) →
