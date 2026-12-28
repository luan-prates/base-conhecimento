---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Camada de infraestrutura categoria"
aula: 8
titulo: "Implementar repository findbyid"
duracao: "04:11"
status: transcrita
conteudo_id: 7734
video_id: "b988dd34-4a38-4a36-afaf-ed49390b2ed0"
temas: []
---

# Implementar repository findbyid

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Camada de infraestrutura categoria](f338-m06-camada-de-infraestrutura-categoria.md)

← [Criar teste repository findbyid](../m06-camada-de-infraestrutura-categoria/f338-m06-a07-criar-teste-repository-findbyid.md) · [Testar e implementar repository findall](../m06-camada-de-infraestrutura-categoria/f338-m06-a09-testar-e-implementar-repository-findall.md) →

## Transcrição

**[00:00]** Agora então nós vamos ver a nossa implementação para validar se esses dois testes que a gente fez aqui, o FindCategoryById e o FindByIdNotFound se estão funcionando. Então vamos trabalhar primeiramente neste cara daqui, ou seja, neste FindById, onde eu passo um registro de ID e ele devolve justamente um objeto, uma instância da entidade. Vamos lá no nosso Repositor, FindApp, Repositors, Eloquent, Category, vamos entrar no nosso FindById, eu recebo aqui o ID da categoria, então primeira coisa, eu vou recuperar então no meu banco de dados minha categoria pelo ID, então eu passo Dispositor, Model, Find.

**[00:49]** O tipo de registrar aqui um FindOrFail, ele registraria um SCP, mas seria um SCP específico do próprio Eloquent, ou seja, um SCP específico do meu próprio ORM, no caso eu quero registrar um SCP não específico do meu ORM, mas um SCP, quando eu o encontrar, desse tipo aqui, que é o NotFoundSCP, que vai estar dentro do meu domínio, então eu vou simplesmente fazer um Find, passo o ID, se não encontrar, vamos lá aqui na variável Category, se não encontrar isto aqui, eu vou instalar um SCP, vou instalar este SCP aqui, NotFoundSCP, vamos criar ele, eu vou estar dentro de SourceCore, inclusive aqui a gente está definindo o nome do SCP que a gente vai criar, SourceCoreDomainException, NotFoundException, SourceCoreDomainException, e aqui vai ser a nossa nova excepção, vamos copiar o nome do nosso SCP, e o nome dela é NotFound, está perfeita, ela simplesmente é uma excepção customizada, só isso, nada mais, vou aqui,

**[02:30]** volta para cá, vou importar ela, importei, já parou, beleza, então se não encontrar a categoria pelo ID, já está a excepção, se encontrou, a gente já tem a categoria aqui, e agora basta simplesmente retornar, nosso NotShowCategory, que simplesmente pega o objeto e converte para o tipo de entidade, depois a gente tem que melhorar ele, ele está simplesmente tornando ele uma nova instância, porque se a gente depois der uma verificação onde eu verifico até o ID, pode dar erro aqui, não pode, vai dar erro, inclusive nesse teste aqui, veja se eu estou verificando o ID, estou verificando o ID, já vai dar um erro, porque aqui eu estou simplesmente retornando a categoria, então a gente vai ter um problema, já para não ter erro, eu já deixo a implementação real, o ID, eu passo o nosso objeto, ID, que é o ID que está no banco, e essa categoria, ela recebe o IDString e converte para o tipo ZeroObject, ou seja, um objeto de valor do tipo ID, agora sim, agora está ok, depois a gente trabalha os demais itens, posso colocar também descrifes e tudo mais, mas aqui por hora está certo, então de certa forma a nossa implementação teoricamente já está para passar pelos dois, pelos dois casos aqui, se não tiver nada errado, vou dar um CTRL ALT L para passar todos os testes e passou, e veja que deu certo, também de primeira.

---

← [Criar teste repository findbyid](../m06-camada-de-infraestrutura-categoria/f338-m06-a07-criar-teste-repository-findbyid.md) · [Testar e implementar repository findall](../m06-camada-de-infraestrutura-categoria/f338-m06-a09-testar-e-implementar-repository-findall.md) →
