---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Testes de integração usecases de gêneros"
aula: 3
titulo: "Testes de integração testar as transactions"
duracao: "03:45"
status: transcrita
conteudo_id: 8035
video_id: "6ee79a4b-aac6-4494-b4c7-d4e2d7d40753"
temas: []
---

# Testes de integração testar as transactions

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Testes de integração usecases de gêneros](f338-m13-testes-de-integracao-usecases-de-generos.md)

← [Testes de integração usecase de criação de gênero](../m13-testes-de-integracao-usecases-de-generos/f338-m13-a02-testes-de-integracao-usecase-de-criacao-de-genero.md) · [Testes de integração usecase de listagem de gênero](../m13-testes-de-integracao-usecases-de-generos/f338-m13-a04-testes-de-integracao-usecase-de-listagem-de-genero.md) →

## Transcrição

**[00:00]** Agora a gente vai fazer o teste mais legal de todos esses aqui, por exemplo, onde eu vou fazer justamente a validação do nosso transaction, por exemplo, persistiu o nosso general, e no momento que for persistir, por exemplo, os relacionamentos entre categorias de general, por algum motivo ali o larve estourou um exception, a mim não importa o exception, é o 500 mesmo, se ele estourou um exception, ele tem que fazer o rollback, não pode persistir na tabela de general, a gente já viu que quando eu passo os dados certinho, tá persistindo certinho, a gente verificou depois, se tá lá no banco certinho, tá tudo ok, mas aqui agora eu vou validar o contrário, eu quero validar que realmente ele fez o rollback, ou seja, inseriu o general, e o exception no momento de inserir o relacionamento, faz o rollback pra mim, então não pode ter nada nem nessa tabela, nem nessa, é isso que a gente vai fazer agora, vou copiar essa implementação aqui de cima, vou deixá-la exatamente como está aqui, vou dar um nome mais clarente, test278.exe, beleza, vamos testar aqui o que vai acontecer, a implementação aqui não muda nada, o que a gente vai mudar aqui, eu não preciso desse disaster, porque não vai ter esses dados no banco, eu vou simular um erro, então pra isso, faço o nosso try, se gerar um exception por qualquer motivo,

**[01:44]** a gente joga esse código aqui, se gerar um exception por qualquer motivo, não pode ter nenhum dado no banco, deixa eu só copiar aqui, pra adiantar pra gente, se gerou um exception por qualquer motivo no momento que foi inserir aqui, então a quantidade de itens na tabela de general tem que ser zero, e na tabela de general também tem que ser zero, ou seja, não pode ter nenhum registro, porque gerou um exception por qualquer motivo, e se não gerar um exception, eu faço simplesmente um disaster, posso até verificar se existe no banco, exatamente como a gente fez aqui, e a gente dá um pra validar o que a gente faz, rodando o teste, está passando, e agora a gente vai usar um exception assistida, um exception de propósito, por exemplo, se por algum motivo falhar, então vamos lá no nosso general, no print, então por exemplo, vou deixar que persista assim no banco o general, certinho, ok, mas no momento foi inserir aqui, por qualquer motivo, gerou um exception, eu vou usar um exception aqui simulado, vou usar um crow, obviamente vou retirar isso aqui depois, nil, exception, pode ser um exception do tipo exception mesmo, bem genérico, também não importa o tipo de exception, já que eu tenho o 500 aqui mesmo, vou gerar esse exception aqui, volto aqui de novo, rodo e vejo que está ok, então quando tem um exception por qualquer motivo, ele faz rollback e no nosso banco de dados não existe nenhum registro,

**[03:28]** esse aí é exatamente o que nós precisamos, e só para não esquecer, eu ponto aqui e dou um ctrl zero, rodo o teste mais uma vez, 100%.

---

← [Testes de integração usecase de criação de gênero](../m13-testes-de-integracao-usecases-de-generos/f338-m13-a02-testes-de-integracao-usecase-de-criacao-de-genero.md) · [Testes de integração usecase de listagem de gênero](../m13-testes-de-integracao-usecases-de-generos/f338-m13-a04-testes-de-integracao-usecase-de-listagem-de-genero.md) →
