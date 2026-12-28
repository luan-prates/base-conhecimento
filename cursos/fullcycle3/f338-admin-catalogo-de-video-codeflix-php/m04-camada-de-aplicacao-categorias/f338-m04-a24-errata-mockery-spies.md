---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Camada de aplicação categorias"
aula: 24
titulo: "Errata Mockery Spies"
duracao: ""
status: material
conteudo_id: 8048
video_id: ""
temas: []
---

# Errata Mockery Spies

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Camada de aplicação categorias](f338-m04-camada-de-aplicacao-categorias.md)

← [Melhorias e correções](../m04-camada-de-aplicacao-categorias/f338-m04-a23-melhorias-e-correcoes.md) · [Camada de infra](../m05-laravel-e-configuracoes/f338-m05-a01-camada-de-infra.md) →

## Conteúdo

NESTE MÓDULO trabalhamos com spies, para validar que os métodos do repositório realmente foram chamados pelo UseCase.

 

Implementação:

/**

 * Spies

 */

$this->spy = Mockery::spy(stdClass::class, CategoryRepositoryInterface::class);

$this->spy->shouldReceive('insert')->andReturn($this->mockEntity);

$useCase = new CreateCategoryUseCase($this->spy);

$responseUseCase = $useCase->execute($this->mockInputDto);

$this->spy->shouldHaveReceived('insert');

 

Mas, este código acima pode ser eliminado, porque é possível garantir que o método insert do repositório realmente foi chamado no próprio mock, exemplo:

$mockRepo = Mockery::mock(stdClass::class, CategoryRepositoryInterface::class);

$mockRepo->shouldReceive('insert')

->times(1)

->andReturn($this->mockEntity);

 

No caso do método findById por exemplo, é possível garantir até os parâmetros enviados:

$mockRepository = Mockery::mock(stdClass::class, CategoryRepositoryInterface::class);

$mockRepository->shouldReceive('findById')

->once() // once equivale a times(1)

->with($uuid)

->andReturn($mockEntity);

 

 

Outro exemplo, que aplicamos no módulo de gêneros:

https://github.com/codeedu/micro-admin-videos-php/blob/laravel-course/tests/Unit/UseCase/Genre/ListGenreUseCaseUnitTest.php#L29

---

← [Melhorias e correções](../m04-camada-de-aplicacao-categorias/f338-m04-a23-melhorias-e-correcoes.md) · [Camada de infra](../m05-laravel-e-configuracoes/f338-m05-a01-camada-de-infra.md) →
