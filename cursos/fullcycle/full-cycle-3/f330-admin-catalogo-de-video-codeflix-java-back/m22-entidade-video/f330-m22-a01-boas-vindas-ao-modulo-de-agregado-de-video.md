---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Entidade Video"
aula: 1
titulo: "Boas-vindas ao módulo de agregado de video"
duracao: "04:27"
status: transcrita
conteudo_id: 9368
video_id: "9c856fd1-6075-4917-9fe9-c12d5fd71c07"
temas: []
---

# Boas-vindas ao módulo de agregado de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Entidade Video](f330-m22-entidade-video.md)

← [Testes de regressão manual com postman](../m21-testes-e2e-de-cast-member/f330-m21-a07-testes-de-regressao-manual-com-postman.md) · [TDD da nova entidade de video](../m22-entidade-video/f330-m22-a02-tdd-da-nova-entidade-de-video.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais um módulo e a mais uma aula. É um imenso prazer que eu dou boas-vindas a vocês para este novo módulo do Agregado Raiz de Vídeo, que é um agregado muito importante porque ele vai sair um pouco do padrão, da caixinha que a gente já veio reforçando nos outros agregados. A gente vai ter boas complexidades a mais, que é como, por exemplo, lidar com arquivos e lidar com integrações com o Google Cloud Storage e com o Revit M3, então vamos colocar um pouquinho aqui de Domain Events. Aqui é um panorama gerado que a gente já veio fazendo e é onde a gente está agora. A gente já trabalhou na categoria, já trabalhamos no gênero, já trabalhamos nos Cast Members e agora a gente vai trabalhar no domínio de vídeo.

**[00:51]** Vamos fazer todos os casos de uso e com foco no Create e no Update, porque eles vão ter maiores integrações, então no Create e no Update a gente vai ter que subir um arquivo para o GCS, um arquivo bruto, notificar a fila do Revit desse arquivo bruto para que ele possa notificar o nosso microserviço de encoding para que ele pegue esse arquivo bruto, decodifique ele em um outro formato mais amigável para o mobile e para o browser e nos devolva qual é a URL desse arquivo encodado para que a gente armazene no administrador de catálogo. Vai ter bastante coisa, estou ansiosíssimo para começar isso com vocês, foi uma preparação bem legal desse último agregado, eu tenho certeza que vocês vão aprender muita coisa e vão se divertir e não podemos deixar de já passar também para vocês entenderem melhor o que a gente vai armazenar nesse nosso agregado raiz de vídeo.

**[01:50]** O nosso agregado vai ter um título, esse título não pode ser nulo, nem ser branco e ele também não pode ultrapassar 255 caracteres, a gente vai ter uma descrição, essa descrição também não pode ser vazia, é obrigatório ter uma descrição, ano de lançamento, esse cara também é obrigatório, se já estreou ou não, duração desse cara, quantos minutos, se ele já foi publicado ou não, é um outro boolean de controle, a auditoria padrão que a gente já tem para tudo, data de criação e data de atualização, rating que é a classificação da idade do nosso vídeo, então esse cara também é obrigatório, olhando pelas regras do negócio, então temos que nos atentar a isso, vamos ter uma thumbnail, que é aquela imagenzinha estática que fica quando o usuário está varrendo pelo nosso catálogo, é a imagem estática, o título e essa imagem no caso é o thumb, a gente vai ter a meia thumb, que é uma imagem reduzida da nossa thumbnail e a gente vai ter um banner, então por exemplo se a gente quiser divulgar o nosso vídeo na página principal ele precisa ter um banner ou divulgar em algum outro lugar, então para isso que vai servir, então são três imagens que a gente tem aqui, além disso a gente tem um trailer, que é uma mídia de áudio e vídeo, que é basicamente um resumo do filme para chamar a atenção e a gente vai ter o vídeo original, o conteúdo original, o URL do conteúdo original, a URL encodada

**[03:37]** e um controle de status para saber se ele já foi encodado ou não, além disso a gente vai explorar também o relacionamento do nosso agregado de vídeo com categorias, o relacionamento do nosso agregado de vídeo com gêneros e o relacionamento do nosso agregado de vídeo com cast members, então membros do elenco e todos esses é de um vídeo para muitos. Bom acho que é isso né, já deu para dar uma pincelada, a gente tem bastante coisa para comentar, vai ser um módulo bem extenso e bem gostoso, com bastante desafio e muita coisa para a gente falar no decorrer do caminho, tá certo? Bom é isso então, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes de regressão manual com postman](../m21-testes-e2e-de-cast-member/f330-m21-a07-testes-de-regressao-manual-com-postman.md) · [TDD da nova entidade de video](../m22-entidade-video/f330-m22-a02-tdd-da-nova-entidade-de-video.md) →
