---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Agregado de genres"
aula: 10
titulo: "Criar a interface do repositório de gênero"
duracao: "05:33"
status: transcrita
conteudo_id: 7936
video_id: "132f6550-67c9-498a-8fed-ad507301bf9f"
temas: []
---

# Criar a interface do repositório de gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Agregado de genres](f338-m10-agregado-de-genres.md)

← [TDD e remover categoria do gênero](../m10-agregado-de-genres/f338-m10-a09-tdd-e-remover-categoria-do-genero.md) · [TDD usecase de listagem de gêneros](../m11-usecase-de-generos/f338-m11-a01-tdd-usecase-de-listagem-de-generos.md) →

## Transcrição

**[00:00]** Ainda falta algo bem importante no nosso domínio, que é justamente a gente definir o comportamento do repositório, do repositor. Então para isso, a gente vai adicionar, vou dar aqui, em search, core, também, temos aqui o nosso repositor, que vai editar o comportamento das demais etapas, como que vai lidar com nossas entidades, e a gente vai criar isso daqui, basicamente isso. Algo que seria interessante, por exemplo, não vai dar certo aqui porque a gente passa especificamente o tipo aqui, mas você poderia ter, é uma opção, por exemplo, para paginação, coisas do tipo, onde a gente não tem um tipo específico de retorno, não passa um tipo específico, a gente poderia, por exemplo, ter uma interface dinâmica, não dinâmica, mas uma interface genérica, e uma interface implementa a outra, então com isso você teria essa distinção, esse reaproveitamento, como é algo bem simples, não tem tanta necessidade.

**[00:59]** Então o que eu vou fazer? Vou dar um ctrl x e s, vou chamar esse cara aqui agora de general, repositor interface, eu nomeio o arquivo aqui também, ele está no mspace errado, não tem problema, onde tiver general aqui, vou dar um ctrl d, vou marcar aqui para diferenciar maiúsculas e minúsculas, ctrl d de novo, ou ctrl h, mais fácil, marco essa opção, onde tiver categoria maiúscula, eu vou passar para general, vamos repassar tudo, onde tiver categoria minúscula, vou passar para general, minúsculo, e onde tiver categoria, não tem nenhum, ok, está ok.

**[01:50]** O que eu faço agora? Ele já está no mspace correto, ele pegou aqui a nossa entidade correta, e é isso, então para o nosso crude em si, pelo menos por enquanto, vamos ter o insert, o findById, o insertAll, o paginate, o update e o delete, bem simples. Depois do nosso de categoria, vamos ter algumas coisas, vamos ter o seguinte, vamos ter algumas ações lá no nosso repositor, exatamente no nosso use case de criação de um novo general, ele vai entrar no ponto seguinte, sabe que a gente vai receber os IDs, os IDs das categorias que eu vou relacionar, general e ID, porém, aqui no nosso repositor de categoria, a gente tem esse cara aqui, o findById retorna justamente a categoria pelo ID ou o histórico exception, eu posso utilizar ele, mas, por exemplo, se eu receber 200 categorias, 200 IDs, no momento que eu for cadastrar o novo general para relacionar um com o outro, perceba que se eu for fazer uma consulta para cada um, embora a nossa lógica já está ok, vai funcionar, mas eu vou estar fazendo uma consulta para cada um, então pensa no desgaste do banco de dados depois em relação a isso, como a gente está pensando em uma aplicação para grande poste, a gente tem que levar em consideração também esses pontos, pontos de performance, o quanto eu vou estressar o meu banco de dados fazendo isso, por exemplo, se eu for relacionar 200 categorias com o meu general, imagina que eu vou usar 200 consultas só para validar se esse cara realmente existe no banco de dados, se realmente o ID vale, aí o que a gente pode fazer depois, não precisa ser agora, mas no momento exato a gente faz isso, eu crio um novo método aqui, ou seja, a nossa interface, o brigo, o nosso

**[03:33]** repositório de categorias, por exemplo, é implementar um novo método que vai recuperar para mim uma lista de categorias, por exemplo, faço um ID com 200 categorias, ele vai lá e retorna todas para mim, então a gente estressa menos o banco, porque eu faço a única consulta, aí depois eu simplesmente vejo lá no meu, por exemplo, meu use case de cadastro de general, se bate a quantidade, por exemplo, passei 200 categorias para o repositório de categoria, se ele retornou as 200, beleza, está tudo certo, pode cadastrar, se faltou alguma categoria, se ele retornou as 198, então faltou duas, ele passou por algum motivo e a gente recebeu dois IDs inválidos, então tem que instalar um exception no primeiro do cadastro, então tem vários detalhezinhos que a gente tem que trabalhar a partir de agora, tem também um ponto depois que vai ser muito, muito, muito legal, porque como a gente está trabalhando um projeto aqui e a gente utiliza o eloquentes do Largo lá na camada de infra e ele utiliza o Active Recorder, então, logo, a gente não tem uma forma de trabalhar com, por exemplo, Unit of Word, para a gente fazer o rollback automático, então o que nós vamos ter que fazer?

**[04:37]** A gente vai ter que criar uma interface que vai permitir a gente trabalhar com questões de rollback, vai ser bem interessante, porque é o seguinte, pensa que a gente teria uma inserção dupla, então nós vamos inserir, por exemplo, um general e a gente vai inserir na tabela pivô, as categorias com dianas, relacionar um com o outro, e se, por exemplo, eu inserir o diana, mas no momento de inserir os relacionamentos deu algum problema, então o que é que eu preciso fazer? Eu preciso de um rollback, então a gente precisa de uma forma de fazer uma transforma sobre isso, ou seja, fazer um rollback, e se deu tudo certo, aí eu faço um commit, vai ser bem interessante, porque a gente tem um cenário, entre aspas, mais complexo, onde a gente vai ter que trabalhar com justamente, lá na nossa camada de infra, com o eloquente do Largo, que é muito bom, mas que utiliza ActiveRecord, então tem esses pequenos detalhes que a gente vai lidar, e vai ser bem interessante, então a gente tem uma dinâmica bem legal para lidar, e é isso aí, é isso aí, e bora para a tática.

---

← [TDD e remover categoria do gênero](../m10-agregado-de-genres/f338-m10-a09-tdd-e-remover-categoria-do-genero.md) · [TDD usecase de listagem de gêneros](../m11-usecase-de-generos/f338-m11-a01-tdd-usecase-de-listagem-de-generos.md) →
