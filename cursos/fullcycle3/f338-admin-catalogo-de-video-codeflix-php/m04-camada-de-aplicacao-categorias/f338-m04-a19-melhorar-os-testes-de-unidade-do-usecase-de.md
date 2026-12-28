---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Camada de aplicação categorias"
aula: 19
titulo: "Melhorar os testes de unidade do usecase de atualizar categoria"
duracao: "02:05"
status: transcrita
conteudo_id: 7532
video_id: "4b442439-98e3-421f-9341-877c066023be"
temas: []
---

# Melhorar os testes de unidade do usecase de atualizar categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Camada de aplicação categorias](f338-m04-camada-de-aplicacao-categorias.md)

← [Criar implementação do usecase de atualizar categoria](../m04-camada-de-aplicacao-categorias/f338-m04-a18-criar-implementacao-do-usecase-de-atualizar.md) · [Criar teste de unidade do usecase de deletar categoria](../m04-camada-de-aplicacao-categorias/f338-m04-a20-criar-teste-de-unidade-do-usecase-de-deletar.md) →

## Transcrição

**[00:00]** agora então a gente vai finalizar aqui o nosso teste do nosso use case de update ele está bem encaminhado, é justamente o teste que a gente faz, do SPI para verificar se a gente está chamando os métodos corretos e enfim, vamos lá vamos aqui no nosso update feito, vou fechar o nosso mockery vamos aqui no nosso SPI a primeira coisa que a gente faz, eu tenho que fazer um mock de SPI do nosso depositor vou SPIar ele aqui eu crio o nosso use case normalmente porém, ao invés de passar o mock do repositório, a gente passa o nosso SPI para verificar se realmente está certinho agora eu vou validar se realmente está chamando, eu passo aqui um SPI para verificar se realmente chamou vou verificar se realmente chamou o método findById e o método update

**[01:50]** vou deixar os dois para garantir que chamou esses dois métodos do nosso depositor o Bojota, o nosso teste passou

---

← [Criar implementação do usecase de atualizar categoria](../m04-camada-de-aplicacao-categorias/f338-m04-a18-criar-implementacao-do-usecase-de-atualizar.md) · [Criar teste de unidade do usecase de deletar categoria](../m04-camada-de-aplicacao-categorias/f338-m04-a20-criar-teste-de-unidade-do-usecase-de-deletar.md) →
