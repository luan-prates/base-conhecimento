---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Usecase de gêneros"
aula: 9
titulo: "Criar teste de update usecase genre"
duracao: "06:32"
status: transcrita
conteudo_id: 7945
video_id: "69eaa157-a5b1-4602-bf7f-566d895b551f"
temas: []
---

# Criar teste de update usecase genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Usecase de gêneros](f338-m11-usecase-de-generos.md)

← [Refactor unit test create genre usecase](../m11-usecase-de-generos/f338-m11-a08-refactor-unit-test-create-genre-usecase.md) · [Criar implementação do update usecase](../m11-usecase-de-generos/f338-m11-a10-criar-implementacao-do-update-usecase.md) →

## Transcrição

**[00:00]** Depois que a gente já criou o nosso use case, que é o mais delicado, entendeu? Todos os processos, por exemplo, o processo de loadback que a gente tem que trabalhar ali com a nossa interface de transactions, também a gente trabalhou com toda a questão de not found quando a gente tenta inserir, então agora fazer os nossos próximos use cases estão mais fáceis, está bem mais fácil agora o nosso processo. Então o que a gente pode fazer, não só pode, mas deve fazer a partir de agora? A gente pode ir para o nosso próximo use case. Então aqui vamos aqui no end source, qual use case a gente vai trabalhar agora? A gente já tem o de create, o de listagem das categorias, listagem de uma única categoria, e agora a gente vai trabalhar, por exemplo, no de update, que vai ser bem semelhante a esse daqui, ao nosso de update do próprio de categorias, a categoria de mygenera, categoria na cabeça.

**[00:48]** Ele vai ser semelhante a esse daqui, não vai ser igual porque tem aquelas questões de transaction e tudo mais. Então vou deixar esse cara aqui aberto, vou abrir aqui o nosso teste, aliás vou criar um teste para isso, o nosso teste vai ficar no end source, unit, use case, genera, vou até pegar esse daqui, vou dar um ctrl shift s e salvar ele com o nome que é manual mesmo, pode ser update, rename, o nome que você quiser, update-genera-use-case-unit-teste. Aqui então a gente começa mudando o nome, update-genera-use-case-unit-teste, aqui a gente vai utilizar o nosso genera, update-genera.

**[01:47]** Ele também vai receber os mesmos detalhes, ou seja, a gente vai enxergar o repositor, a gente vai enxergar o de categoria, porque o que acontece no update? No update, o front-end, que é o object, ele vai enviar para mim, não importa se é object, pode ser build, enfim, não importa, ele vai enviar para a gente as categorias de todo jeito. Então de qualquer forma a gente vai ter que atualizar isso no banco, se ele tiver ou não categoria você vai enviar, nem quer nenhum array vazio, mas vai enviar, então o procedimento que a gente fez de create lá, é exatamente o mesmo que a gente vai fazer aqui, muita coisa que vai ser copiar e colar. Então a gente cria o id, faz o update, faz o build, ele tem retorno agora um genera-output, eu só vou mudar aqui esses nomes, onde está create eu vou colocar update, vou mudar um por um, então teste-update, perfeito, estou utilizando nosso genera-use-case, que a gente não tem esse carimbo, eu precisei dar um erro, vamos ver aqui, repositor é o mesmo, transactor é o mesmo, nosso mock de categoria repositor é o mesmo, nosso de create aqui, create-input-id, está certo o nome, só que é o de update, depois a gente trabalha nele, ele vai devolver para a gente agora um gen, update-output-id, isso aqui é para testar

**[03:29]** justamente que ela é certa, a gente vai utilizar nosso genera-update-genera-use-case, passamos os valores fakes, perfeito, e vamos passar o nosso mock, update-input, deixa eu mudar aqui nossos imports, aqui onde está os nossos de jogo, cadê, cadê, aqui, está de create, vamos mudar aqui para update, a gente não tem este que usa ainda, por isso o erro, ok, vamos ir item por item, mock-entity, mesma coisa, não é a mesma coisa na verdade, quando a gente está mockando a entidade aqui no nosso update, ela é diferente, porque agora a gente tem um id, a gente tem todas as informações da entidade, depois a gente vê isso, mockando o repositório, mockando a transaction, perfeito, repositor perfeito, e isto aqui a gente muda, no update lá que a gente vai replanar, eu vou replanar o id, ou seja, quais são os dados que eu vou receber de entrada para renomear um genera, vai ser o nome e as categorias, só isso, vou atualizar o status, posso, então vou deixar o string também, nosso próximo

**[05:11]** mock é de geral, se eu rodar os testes, obviamente não vai passar, deixa só ver se essa questão do mock da entidade, a gente precisa mudar nela, na realidade aqui está ok, porque basicamente ele já está criando uma entidade com o id dela, tudo certinho, e no nosso teste de integração sim que a gente precisa tomar mais cuidado com isso, mas aqui está ok, beleza, o teste está feito, vou rodar, obviamente para não passar, deixa eu mandar o jogo aqui, vou rodar com o próprio PHPTest, topnfail, e não está passando o nosso update, perfeito, se eu tirar aqui o nosso topnfail, vai ver que não está passando o nosso update, e o nosso update é certo, não tem que passar mesmo, nem o nosso update, nem o nosso update categoria Então está ok, o teste, embora a gente não fez agora o ciclo de tdb passo a passo, mas como o teste é bem semelhante tanto para o nosso cadastro que a gente já fez antes, quanto aqui para o nosso update, então é mais fácil a gente fazer dessa forma, o importante é que você já saiba que o ciclo de tdb é baby steps e tudo mais, e está ok, então bora fazer a nossa implementação do nosso use case de general de update, topnfail.

---

← [Refactor unit test create genre usecase](../m11-usecase-de-generos/f338-m11-a08-refactor-unit-test-create-genre-usecase.md) · [Criar implementação do update usecase](../m11-usecase-de-generos/f338-m11-a10-criar-implementacao-do-update-usecase.md) →
