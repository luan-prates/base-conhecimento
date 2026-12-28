---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra CastMembers"
aula: 31
titulo: "Teste do List com busca textual"
duracao: "04:05"
status: transcrita
conteudo_id: 9031
video_id: "37c1b558-c51a-4e35-ad3e-f0b27de9ea87"
temas: []
---

# Teste do List com busca textual

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra CastMembers](f336-m13-infra-castmembers.md)

← [Teste do List com paginação](../m13-infra-castmembers/f336-m13-a30-teste-do-list-com-paginacao.md) · [Teste do List com ordenação](../m13-infra-castmembers/f336-m13-a32-teste-do-list-com-ordenacao.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nessa aula aqui a gente vai partir para a nossa busca textual, né? Para verificar a busca textual, que a gente já verificou lá no repositório. Mas a gente vai dar um double check aqui também pelo use case, ok? Então eu vou criar aqui um cara igual a esse cara, porém, né, eu vou chamar ele de list by text, ou search. Search by text, né, faz mais sentido. Ok, bom, search by text. E novamente, né, a gente vai pegar uma ideia aqui no nosso repositório, como a gente fez. Pegar esses carinhas aqui. Nesse carinha em específico, eu tenho aqui, né, os nomes que eu crio e eu acabo criando a lista a partir deles. Então vamos voltar lá no nosso list cache member.

**[00:46]** Ok, search by text. E aí tem, né, o que a gente passou aqui, o inline data, né, que a gente pegou lá, na verdade, não passou aqui, é isso que a gente pegou ali de exemplo. Vamos colocar aqui também, né, string search, aí eu tenho a página, o per page, a quantidade de itens e a quantidade total que eu espero. Aqui também eu vou criar uma lista, né, com names to generate, ok? Que aí cria com a nossa lista. E eu não sei se eu já tenho, né, o generate by list, get item cache members list by names. Será que eu já tenho algo assim? Vamos ver lá. List by names, é, até tenho já um by names.

**[01:31]** Então ok, vamos lá, list by names, e aí a gente passa, né, names to generate. Names to generate, ok. Bom, ok então, address range, vamos ver, ok, aqui o generate. O que eu preciso aqui, né, string search, lá no meu input, agora a gente tem um search aqui sim, ok? No meu input eu tenho o page, o per page, continua tendo, né, e expect quantity items returned, que é a quantidade que eu espero que retorne, e a quantidade que eu espero total, porque o total vai mudar também de acordo com a busca pessoal que eu fizer, ok? Então bom, deixa eu só voltar aqui, search, names to generate.

**[02:21]** Ah, na verdade o search, né, tem que estar aqui o search. Acabei colocando names to generate, mas, peraí que equívoco. Ok, search, não preciso, e search, ok. Em tese, é esse aqui o nosso teste, a gente passa uma lista de nomes, né, ele vai gerar aqui, baseado nessas listas de nomes, vai salvar no banco, daqui a pouco ele vai trazer o banco aqui, fazer o nosso list, né, passando aqui uma busca textual, e ver se ele realmente vai filtrar esses caras, ok? Então vamos ver aqui, vamos no teste, já vai ter aparecido aqui o nosso teste da busca textual, esse carinha aqui, e a gente tenta rodar ele, vamos ver. Belezinha, rodou tudo.

**[03:14]** Eu vou pegar aqui todos aqui que a gente tem no list, cache members, e rodar pra ver se continua tudo, se está tudo certinho, belezinha. Vamos ver. Opa, continua tudo passando, belezinha. Então, até aqui tudo certo, fizemos aí a nossa busca textual também, só pra fazer aquele double check ali no use case, se realmente a busca textual está funcionando bonitinha. Na próxima aula a gente parte aí então pra fazer o nosso, nossa busca, a busca ali onde eu ordeno, né, não vai nem ter uma filtragem nem nada, eu vou só ordenar e ver se a ordem está vindo bonitinha, e aí, como vocês devem lembrar, né, quando a gente ordena a gente precisa fazer um pouquinho diferente ali pra bater a ordem certinha, mas vai ser legal a gente fazer aí. Na próxima aula a gente faz e a gente fecha aí o nosso use case de listagem também, beleza?

**[04:01]** Então, muito obrigado por estar comigo mais uma aula e até a próxima. Abração, valeu!

---

← [Teste do List com paginação](../m13-infra-castmembers/f336-m13-a30-teste-do-list-com-paginacao.md) · [Teste do List com ordenação](../m13-infra-castmembers/f336-m13-a32-teste-do-list-com-ordenacao.md) →
