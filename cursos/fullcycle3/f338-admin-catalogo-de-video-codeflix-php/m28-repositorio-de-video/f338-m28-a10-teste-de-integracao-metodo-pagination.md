---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Repositório de vídeo"
aula: 10
titulo: "Teste de integração método pagination"
duracao: "03:55"
status: transcrita
conteudo_id: 8840
video_id: "c16538fb-a9b3-48f1-9b21-8eb0c6b410ea"
temas: []
---

# Teste de integração método pagination

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Repositório de vídeo](f338-m28-repositorio-de-video.md)

← [Teste integração find all](../m28-repositorio-de-video/f338-m28-a09-teste-integracao-find-all.md) · [Teste de integração método pagination com data providers](../m28-repositorio-de-video/f338-m28-a11-teste-de-integracao-metodo-pagination-com-data.md) →

## Transcrição

**[00:00]** Continuando a saga de testes e integração, ou seja, teste de integração e a implementação do repositório. O que nós vamos fazer agora? É testar justamente o Pagination e vamos lá. Vamos buscar aqui o nosso teste, vamos pôr aqui Pwned, um teste, esse aqui depois a gente já pode fazer com o DataProvider, testar várias coisas. Esse aqui já foi implementado para mim, vamos ver o que a gente tem. Criamos 10 registros, temos o Paginate passando a página 1, total por páginas 5, não vou passar o total por páginas, vou passar apenas 1, e aqui no final das contas a gente está verificando se o total de registros foi 15, que é o valor de full, só que eu vou inserir aqui no caso 50 registros, aí o total, como esse cara aqui retorna algo que implementa esse Pagination Interface, se ele por sua vez vai ter os metas retornados, os itens, o total, last page, first page, current page, to, from, a gente tem todas essas informações e ele já pré trouxe aqui para a gente.

**[01:17]** Então o total de registros no caso vai ser 50, ele tem que retornar apenas 15 registros, a current page 1, total por page vai ser 15, last page, nem precisa verificar isso, já está ok para mim, vou rodar, obviamente vai falhar, falhou, tem que falhar mesmo, e agora vamos simplesmente implementar aqui, depois a gente testa as variações, a implementação é bem simples, olha só que ele já traz aqui para mim tudo meio que previamente pronto, é genial esse package, essa extensão, vamos ver, vamos pegar o nosso model, está filtrando, ver se aplicou no nosso order, aplicou no order, o page ele já vai pegar por default, ele já trouxe inclusive para mim passar o page aqui, nos outros a gente não passou o page, porque a gente considera o page como o request param.

**[02:14]** Vamos deixar desse jeito para a gente testar, aqui no final está retornando o result, mas só que aqui a gente não vai utilizar o nosso convert, porque agora a gente retorna o nosso presenter, a gente já tem um presenter que faz isso, que é esse presenter aqui, esse pagination presenter, então vamos retornar ele, e ele espera justamente um objeto de pagination, vamos retornar aqui o nosso new pagination presenter, e ele já implementa essa interface, e aqui eu simplesmente passo o nosso result, olha que coisa linda, vamos retornar todas as colunas, está tudo ok, maravilha, vamos testar, passou de primeira, agora se quiser fazer aqui, vamos fazer o nosso per page, aí já muda as coisas, que por per page o count tem que ser 10, e eu posso fazer agora um teste per page também, implemente per page 1, beleza, é isso que a gente vai fazer, muita gente vai utilizar um data provider, passa o page 2, beleza, beleza, beleza, per page agora passa a ser 10, volta de novo, falhou, não encontrou o parâmetro per page, aqui não é per page, é page total page, por que está chamado per page, não vale mais sentido, volta de novo, e passou, maravilha, é exatamente o que a gente precisa.

---

← [Teste integração find all](../m28-repositorio-de-video/f338-m28-a09-teste-integracao-find-all.md) · [Teste de integração método pagination com data providers](../m28-repositorio-de-video/f338-m28-a11-teste-de-integracao-metodo-pagination-com-data.md) →
