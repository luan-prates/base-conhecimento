---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Laravel e configurações"
aula: 1
titulo: "Camada de infra"
duracao: "02:10"
status: transcrita
conteudo_id: 7719
video_id: "9f48e246-038a-4aaf-930a-15145c43ee79"
temas: []
---

# Camada de infra

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Laravel e configurações](f338-m05-laravel-e-configuracoes.md)

← [Errata Mockery Spies](../m04-camada-de-aplicacao-categorias/f338-m04-a24-errata-mockery-spies.md) · [Instalando o laravel 9 com docker](../m05-laravel-e-configuracoes/f338-m05-a02-instalando-o-laravel-9-com-docker.md) →

## Transcrição

**[00:00]** Finalmente, agora a gente vai trabalhar na camada mais debaixo ali da arquitetura limpa, que é justamente na nossa camada de infra, e agora entra finalmente o largo. Agora tudo fica mais fácil, trabalhar com testes, utilizar outras extensões, ter um ambiente mais robusto, ter um framework que está tudo suporte, e é exatamente isso que a gente vai trabalhar a partir de agora. Vou só mostrar aqui onde a gente está, baseado na imagem da arquitetura limpa. Nós estamos aqui, exatamente agora nesse ponto, que é justamente o nosso Controllers, Presenters, Gators, e entra também agora toda a questão de banco de dados, agora sim entra banco de dados, agora sim entra decisões técnicas, ou seja, qual banco de dados eu vou utilizar?

**[00:45]** Vou utilizar o MySQL. Agora eu vou trabalhar com o que? Com o API? Vai ser um projeto web? A gente vai trabalhar com o API? Então tudo isso entra a partir de agora. Então a partir desse momento a gente começa a construir a nossa infra, que é justamente não exatamente um diretório infra, como mais ou menos o projeto, ou seja, é a recomendação do DDD, que você tem ali o domain, os Eclipse, os applications, e temos a infra. No caso do Largo, o próprio Largo em si, ele é a infra, porque é um esqueleto pronta, um projeto robusto, a gente pode considerar ele por si só a infra, nós vamos trabalhar justamente nessa camada. E na infra, a gente toma a decisão, se eu vou trabalhar com esse projeto, ele vai ser um API? Porque pra mim, quanto faz? Nosso coração está pronto, ou seja, a nossa entidade, nossos users, está tudo pronto.

**[01:32]** Agora, se esse projeto rodar com API, se ele vai ser, por exemplo, um CLI, quanto faz? Pra mim não importa. O importante agora é que agora a gente toma as decisões mais técnicas, então vamos utilizar o Largo, obviamente podia ser qualquer outro framework, e principalmente vamos criar a nossa API. Então esse é a implementação a partir de agora. Então a gente vai trabalhar com a formação mais técnica a partir de agora, com as decisões, as especificações mais técnicas. E é exatamente isso que a gente vai trabalhar a partir de agora, a gente vai entrar nesse passo aqui. É isso aí, e bora desenvolver.

---

← [Errata Mockery Spies](../m04-camada-de-aplicacao-categorias/f338-m04-a24-errata-mockery-spies.md) · [Instalando o laravel 9 com docker](../m05-laravel-e-configuracoes/f338-m05-a02-instalando-o-laravel-9-com-docker.md) →
