---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Parametrizações da camada de Infra"
aula: 11
titulo: "Criando teste unitário do model de vídeo"
duracao: "03:22"
status: transcrita
conteudo_id: 8828
video_id: "01d75182-27c2-4afb-b6d8-c46ccce26a67"
temas: []
---

# Criando teste unitário do model de vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Parametrizações da camada de Infra](f338-m27-parametrizacoes-da-camada-de-infra.md)

← [Criando os relacionamentos entre as tabelas nos models](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a10-criando-os-relacionamentos-entre-as-tabelas-nos.md) · [Criar factory de vídeo](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a12-criar-factory-de-video.md) →

## Transcrição

**[00:00]** Agora, só para finalizar a modelagem da nossa tabela de vídeo, o que ainda falta fazer nela? Justamente, deixar aquelas questões do ID e tudo mais prontinhos. A gente pode utilizar como referência, por exemplo, a própria tabela de categorias e ela vai ter todos estes atributos aqui, inclusive, a gente tem que usar o nosso teste unitário para ela. E já tem uma dinâmica pronta para fazer isso. Então, antes mesmo de fazer, ou seja, deixá-la certinha como tem que ter, por exemplo, tem que ter o fillable, tem que ter o incrementing, tem que ter o caches, etc. Antes de fazer isso daqui, eu já vou criar o nosso teste. Então, a gente já tem um teste pronto para isso, ou seja, uma dinâmica de teste pronta para isso. Então, o que tem de testes? Temos aqui o nosso unit, temos aqui o nosso app, models, nós já temos, por exemplo, outros testes. Vou pegar o próprio categor, veja que é bem simples, dou um ctrl shift s, salvo ele com o nome de vídeo unit test, nomeio aqui para vídeo unit test, vou mudar o que a gente quer categor, e colocar vídeo, pegar o nosso model vídeo.

**[01:02]** Então, o nome do model é o vídeo, beleza, ele precisa ter essas duas crates, quais são os fillables dele? Para definir os fillables, vou pegar aqui o nosso próprio model vídeos, o migration vídeos, o fillable é id, id, o title, description, ano de lançamento, vamos lá, ano de lançamento, open it, rating, duration, e são estes os fillables que eu preciso ter, sem isso daqui vai dar erro mesmo, quais são os casts que eu preciso ter, o id, executive e o cast member, e basicamente é isso, veja que nossa dinâmica de teste aqui ficou bem legal, se eu rodo este teste aqui, dou um ctrl alt f, falhou, tem que falhar mesmo, justamente porque a gente não implementou estes carinhas aqui, então vamos lá no nosso model vídeo e vamos implementar isso, começando então pela crate, então a gente precisa utilizar esta crate, soft deletes, ela vai dar erro e tem que dar erro mesmo, aqui vamos implementar a nossa crate, soft deletes, importa o nosso soft deletes, o que mais precisa ter?

**[02:44]** Eu posso até copiar aqui de categoria para facilitar, fillable, incrementing, este increment já está de full no base de teste, se eu não passo este incrementing, que o valor dele é de full de true, ele já vai dar um erro no nosso teste, eu pego do nosso teste, quais são os filhos que eu preciso, são estes, são os testes guia, exatamente como tem que ser, quais são os castings, os cast padrão, e agora está certo, vamos rodar aqui então de novo, ctrl alt f, e vá lá, passou, então com isso agora a dinâmica do nosso model de vídeo está ok também.

---

← [Criando os relacionamentos entre as tabelas nos models](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a10-criando-os-relacionamentos-entre-as-tabelas-nos.md) · [Criar factory de vídeo](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a12-criar-factory-de-video.md) →
