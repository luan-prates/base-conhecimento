---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Genre"
aula: 11
titulo: "Refatorar o namespace da interface do elasticsearch"
duracao: "07:32"
status: transcrita
conteudo_id: 11427
video_id: "e7952210-0983-4b1e-9bac-f3d9d42aee92"
temas: []
---

# Refatorar o namespace da interface do elasticsearch

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Genre](f339-m15-genre.md)

← [Criando o repositório de genre](../m15-genre/f339-m15-a10-criando-o-repositorio-de-genre.md) · [Criar um abstract base repository](../m15-genre/f339-m15-a12-criar-um-abstract-base-repository.md) →

## Transcrição

**[00:00]** Então agora a gente vai fazer uma refatoração bem importante e é por isso que testes ele é extremamente fundamental. Por exemplo, se eu ver aqui o nosso terminal, eu vou rodar um teste antes e depois, porque essa refatoração vai quebrar muita coisa. Vou pegar o PHP Artisan, teste, rodei todos os testes, tá tudo passando bonitinho, beleza. Agora vamos fazer a refatoração e ver se continua passando. A refatoração vai pegar tanto a questão de testes, no caso do namespace e etc, também quanto o nosso core. Então a gente cria aqui esse contrato, infra, especifico para a categoria, mas ele não é só de categoria, ele vai ser reutilizado. Então o que a gente tem de estratégia? A gente tem aqui esse seedwork, onde tudo que eu vou reaproveitar, a gente joga aqui dentro.

**[00:46]** Então aqui dentro eu vou criar um novo diretório, dentro do seedwork, chamado infrac, beleza. Com contratos relacionados a parte infra, eu jogo pra cá. Então eu vou pegar esse cara aqui, esses contratos, e movo pra cá, pra dentro de infrac, infrac seedwork, beleza, já movi, se rodar meu teste agora vai quebrar uma porrada de coisa. Agora vamos voltar aqui, lembrando de escolher aqui, seedwork, infrac, contratos, perfeito. Vou atualizar aqui o namespace, agora ficou seedwork, infrac, contratos, perfeito, tá certo.

**[01:34]** Primeira coisa que a gente vai quebrar, lá no nosso AppServiceProvider, então esse cara aqui, importando esse namespace, agora é seedwork, perfeito. Já corrigi ali, e vai ter uma série de outros erros, então eu vou deixar o erro estourar aqui pra gente ir corrigindo o erro na raiz de cada um, volta aqui, j, teste, já falhou aqui, vamos ver onde falhou, lá no nosso, vamos ver qual teste falhou. Pelo jeito é um erro lá no nosso AppServiceProvider, vou dar um ctrl-shift-t pra ler aqui.

**[02:31]** Aqui tá certo, tá ok, o namespace que tá certo, o import que realmente tá certo. Então aqui tá ok, então vamos corrigir aqui um a um, item por item. Enfim, a gente vai utilizar esse cara lá na implementação aqui, porque aqui ó, este carinha, FlashClient, a gente tá pegando de categoria, agora ele é de seedwork, perfeito. Aí eu tenho que mandar também no repositório, tanto no repositório quanto no teste, vou mandar no teste primeiro pra não esquecer, aqui no teste, esse cara aqui tá pegando de categoria, agora ele é de seedwork, perfeito, então aqui eu corrigi também, agora eu vou pegar aqui o nosso repositório, de general, general, repository, começo por este, aqui eu corrijo este namespace, aqui na janela, seedwork, perfeito, e agora eu vou no teste desse cara.

**[04:04]** Perfeito, vamos rodar aqui o teste novo, ver o que acontece, adstamp-test, vou dar um composer-tank-autoload, vou usar o autoload da nossa aplicação, vou dar uma série de ilhas aqui, tank-access-class não existe, core-category, aqui realmente tá errado, talvez eu tô importando errado ainda lá no default-store, porque ele tá dando um erro no nosso provider. Aqui, o elastic-driver, aqui também, no nosso driver, quando a gente faz o bind pra utilizar um pacote específico, e é quase um adapter esse cara aqui, porque a gente tá adaptando esse pacote pra atender a nossa interface, então ele fica bem próximo aí do adapter.

**[05:07]** Vamos rodar aqui, php-art-stamp-test, ainda tá dando um erro, bind-resolution, a fotoração sempre é algo complexo, mas, eu vou ver esse cara aqui, é o que tá certo, realmente tá certo, implementar a interface bonitinha, beleza, ver aqui, aqui também tá certo. Vamos ver, o que nosso erro aqui tá trazendo, o que ele tá falando?

**[05:57]** Esse cara aqui não existe, deixa eu dar um ctrl-shift-f e verificar se tem algum lugar que tá utilizando isso, ctrl-shift-f, vou colocar esse aqui, e aqui esse export-teira, ah, tá aqui também errado, não tem muita fotoração, menos um, disse que ia quebrar os testes, eu nem tinha me dado conta, aliás, já tá quebrando os testes, né? E por último, a gente tem o stub aqui também, perfeito, vejo que não tem mais nenhum, agora se eu rodo, agora sim, espero que resolveu.

**[06:55]** Vamos ver, olha só, fotoração feita, por isso que teste é algo bem importante, como a gente tinha errado o namespace, ou seja, eu tinha utilizado essa interface do repositório atendendo apenas a categoria, e ela é algo comum, que eu vou utilizar ela para vários repositórios, então, fez sentido nesse caso aqui justamente trabalhar o conselho de inversão de dependência, e jogar ela para o Studio Works, onde eu posso aproveitar em todos os repositórios, que é o que faz mais sentido nesse caso aqui. Então é isso aí, e bora continuar.

---

← [Criando o repositório de genre](../m15-genre/f339-m15-a10-criando-o-repositorio-de-genre.md) · [Criar um abstract base repository](../m15-genre/f339-m15-a12-criar-um-abstract-base-repository.md) →
