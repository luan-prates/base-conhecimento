---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Decomposição de monolíticos para microsserviços"
modulo: "Modularizando"
aula: 3
titulo: "Subdomínio de Pagamentos"
duracao: "02:33"
status: transcrita
conteudo_id: 16801
video_id: "c87bb46d-200e-435c-ad47-0bf60c8b606e"
temas: []
---

# Subdomínio de Pagamentos

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Decomposição de monolíticos para microsserviços](../f422-decomposicao-de-monoliticos-para.md) › [Modularizando](f422-m04-modularizando.md)

← [Subdomínio do Catálogo](../m04-modularizando/f422-m04-a02-subdominio-do-catalogo.md) · [Subdomínio de Hóspedes](../m04-modularizando/f422-m04-a04-subdominio-de-hospedes.md) →

## Transcrição

**[00:00]** Bom, agora nós vamos extrair do nosso monolito o subdomínio de pagamentos. Para isso, eu já criei aqui o novo projeto e eu já criei também os diretórios que nós vamos precisar. Para nós relembrarmos, eu vou abrir aqui o diagrama, eu ajustei o diagrama para a forma como estava antes, agora eu vou salvar, vou versionar também o nosso repositório, tá? Aqui em pagamentos, nós temos uma única entidade, que é a entidade Payment. Então, será bem simples, né? Nós vamos aqui no nosso domínio, no domínio do monolito e iremos copiar aqui ou, na verdade, extrair, recortar a classe Payment e vamos colar aqui dentro de Entities. Nós iremos também extrair aqui o enum de PaymentStatus. Nós vamos precisar aqui dentro. Beleza. E aqui, em Events, nós vamos também extrair PaymentStatus de Entity. Agora, em Repositórios, nós precisamos também extrair o repositório de pagamentos.

**[00:57]** E beleza, é isso aqui que nós precisamos por enquanto. Nós vamos aqui ajustar as dependências. Agora nós precisamos também adicionar a dependência ao projeto compartilhado, já que nós precisamos pelo menos daquela classe AggregateRoot e também precisamos da classe DomainEvent. Então, vamos adicionar aqui, verificar se agora nós não teremos mais nenhum erro. Beleza, nenhum erro até agora aqui na parte de pagamentos, porém nós temos um erro na camada de aplicação. Então, vamos primeiro importar aqui as dependências, colocar este novo módulo, Beleza, se nós observarmos agora, nós não temos mais os erros aqui em event handlers e nos use cases. E não temos também os erros de infraestrutura que nós tínhamos antes. Então, com essas dependências ajustadas, o nosso projeto continua funcionando agora.

**[01:45]** Bom, nós precisamos fazer o ajuste das namespaces, né? Se nós observarmos aqui, a namespace está desatualizada, está de acordo com o projeto monolítico que nós tínhamos. Então, nós vamos agora refatorar usando o Hider, ajustando aqui as namespaces. Beleza, ele ajustou aqui as namespaces e também atualizou todas as referências. Observe, por exemplo, aqui em Payment Builder, lá nos nossos testes, que agora nós temos aqui a referência correta, tá? Alguns usings aqui, algumas referências, elas ficaram desatualizadas, porém depois nós podemos fazer um ajuste nessas classes. Bom, para nós verificarmos se tudo continua funcionando, nós precisamos executar os nossos testes. E, mais uma vez, os testes foram executados com sucesso.

---

← [Subdomínio do Catálogo](../m04-modularizando/f422-m04-a02-subdominio-do-catalogo.md) · [Subdomínio de Hóspedes](../m04-modularizando/f422-m04-a04-subdominio-de-hospedes.md) →
