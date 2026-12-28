---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "PostgreSQL para desenvolvedores"
modulo: "Conceitos fundamentais"
aula: 5
titulo: "04 - Conceitos fundamentais 3"
duracao: "08:48"
status: transcrita
conteudo_id: 18685
video_id: "3f26cafc-358a-4608-8358-69a6954a3177"
temas: []
---

# 04 - Conceitos fundamentais 3

[Full Cycle 4.0](../../00-full-cycle-4.md) › [PostgreSQL para desenvolvedores](../f426-postgresql-para-desenvolvedores.md) › [Conceitos fundamentais](f426-m01-conceitos-fundamentais.md)

← [Conceitos fundamentais 2](../m01-conceitos-fundamentais/f426-m01-a04-conceitos-fundamentais-2.md) · [Conceitos fundamentais 4](../m01-conceitos-fundamentais/f426-m01-a06-conceitos-fundamentais-4.md) →

## Transcrição

**[00:00]** Bom pessoal, vamos lá. Terceira aula aqui do nosso módulo de nivelamento, né? Vamos falar um pouquinho aqui de constraints e validações. Pensa assim que o banco tem que ser o guarda-costas aqui, vamos lá, da sua aplicação, certo? Quando a gente cria uma API, a gente faz um monte de validação, né? Com a biblioteca, né? Seja qualquer linguagem, o Zod no TypeScript, o Pydantic no Python. Bom, N formas de a gente fazer validações dentro das nossas aplicações. E aí quando você usa uma biblioteca dessa ou validações de negócio mesmo na sua API, você fala aí, pô, meu código está garantido, eu sei que eu não vou ter problema, eu não preciso ter essas validações, esses controles todos no banco de dados.

**[00:57]** eu posso fazer o banco de qualquer jeito. Não de qualquer jeito, mas sem tanto esmero. E aí que entra uma ilusão. Todo código falha, pessoal. Todo backend pode ter e eventualmente terá bugs. E aí você pode ter um cenário ainda mais catastrófico, porque alguém cria um script que insere dados direto no banco, pulando a API, por exemplo. Então... Você ter regras só dentro da sua aplicação não é a melhor prática para um sistema complexo e crítico. É importante que quando você faz a modelagem de dados no seu banco de dados, é importante pensar que o banco é essa última linha de defesa.

**[01:49]** E uma regra de negócio não pode quebrar de maneira alguma. Ela tem que estar também inserida no banco de dados de alguma forma. Geralmente constraints é o jeito mais comum da gente fazer isso, certo? Então, é legal ter isso em mente. Só as validações da API podem e geralmente quebram e não são o suficiente para garantir a regra de negócio que não pode ser prejudicada de nenhuma forma, certo? Então, vou falar aqui de alguns tipos, tá? Eu acho que o principal aqui talvez seja o Not Null. Ela talvez seja a mais subestimada de todas, o Not Null.

**[02:42]** O inventor da referência nula na programação chama isso de um erro de um milhão de dólares. Devido à quantidade de softwares que já travaram por conta do famoso Null Pointer. Todo mundo aqui já teve o Null Pointer Exception. Então vamos lá. Se alguma coluna é obrigatória, ela tem que ser declarada como Not Null. Ela tem que ser declarada como Not Null. Isso otimiza o armazenamento e garante que a sua aplicação nunca vai lidar com dados fantasma. Então, é importantíssimo a gente levar em consideração essas constraints. Na hora da gente fazer a modelagem do banco de dados, certo? Vamos lá então.

**[03:36]** Deixa eu pensar aqui de um jeito de falar de outras aqui. Vamos falar da Unique, né? A Unique é legal. Imagina que você tem uma tela de cadastro lá. Vamos lá. Isso aqui é bom. Acontece bastante, dependendo até da velocidade de internet isso. Imagine que você tem uma tela de cadastro lá. E aí o usuário preenche o e-mail, clica em salvar, aí não acontece nada. Ou clica duas vezes em salvar, porque tá acostumado a clicar duas vezes pra abrir um arquivo, por exemplo. Clica duas vezes em salvar. E aí a API recebe duas, três, quatro requisições simultâneas. E aí, seu código tá fazendo o quê lá? Ah, select asterisco, por exemplo, from users.

**[04:24]** WearEmail igual a X. Aí as três requisições que você recebeu, que o cliente clicou lá, as três consultam o banco, as três veem que o e-mail não existe no banco, as três passam no if e as três executam o insert. Muito bom. Agora você tem três usuários com o mesmo e-mail no banco de dados. Olha aí. O único lugar que você consegue travar isso... com 100% de garantia em milissegundos, é no banco de dados. E a Constraint Unique garante isso, ela trava a linha, ela aceita o primeiro e devolve o erro para os outros. Então, essa é uma outra constraint bem importante que a gente tem que usar aqui.

**[05:12]** Vamos falar aqui um pouco de Foreign Key também, que eu acho que é um outro controle dentro do banco que é essencial. As chaves estrangeiras, né? A UFK, a Foreign Key, elas evitam dados incorretos. Então, você não pode ter uma venda, por exemplo, no e-commerce de novo, uma venda ligada a um produto que não existe. Certo? Então, você usa geralmente chaves estrangeiras pra resolver isso. Mas o grande debate aqui são as ações de delete, né? Porque quando você tem lá o onDeleteCascade, isso funciona como uma bomba, né? Porque se você deleta uma categoria, vamos supor, você tem categoria e dentro da categoria você tem produtos, né? Você tá com a Oda, Elite ou Cascade. Quando você deleta a categoria, ele silenciosamente vai lá e deleta todos os produtos que estavam na categoria.

**[06:14]** Ou seja, pode abrir um buraco aí de dados, de informação que você não queria. É perigoso, é perigoso, principalmente em bancos de dados complexos, assim, tem muito relacionamento. A recomendação para esses sistemas que são críticos é usar on delete strict. Ou seja, em vez de ele sair deletando tudo que está associado à chave estrangeira, ele bloqueia a exclusão e ele te obriga a tratar o que vai acontecer com os filhos. Então, em vez de você deletar e ele sair deletando o resto, ele não deleta. Ele vai falar, olha, para deletar isso, eu tenho que resolver todos esses outros caras aqui. Pode parecer chatinho, pode parecer chato, mas aí eu vou ter que fazer um puta trabalhão para deletar esse cenário.

**[07:06]** Mas é importante para evitar esse tipo de problema de deletar outros dados que você não queria por algum erro específico. Então, o delete cascade, ele vai fazer automático. O delete restrict, ele vai restringir, certo? Muito bom. Vamos aqui, então, mais uma validação, que é o Check Constraints. Eu acho que esse aqui, você pode colocar regras condicionais na tabela. É a regra de negócio na tabela. Você quer garantir que nenhum produto tenha um desconto maior que o preço? Você pode pôr um check que o desconto sempre seja menor ou igual ao preço. Quer garantir que uma string de status só aceite valores específicos?

**[07:55]** Por um check que o status é ativo ou inativo, por exemplo. Isso evita que o desenvolvedor faça o update errado ou coloque um status que quebre a sua aplicação, front-end. Você pode fazer um check e isso impede, garante um pouco mais de estrutura de que pode vir de falhas da sua aplicação ou de algum desenvolvedor menos experiente acontecendo aqui e trabalhando. operando com esse banco. Antes do próximo tema aqui da aula de nivelamento, vamos fazer uma demonstração desse check aqui.

**[08:41]** Eu vou abrir aqui o terminal e vou fazer uma demonstração para vocês entenderem um pouco melhor o que eu estou falando, certo? Até o próximo vídeo.

---

← [Conceitos fundamentais 2](../m01-conceitos-fundamentais/f426-m01-a04-conceitos-fundamentais-2.md) · [Conceitos fundamentais 4](../m01-conceitos-fundamentais/f426-m01-a06-conceitos-fundamentais-4.md) →
