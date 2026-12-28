---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Teste manual API videos"
aula: 6
titulo: "Testar manualmente a api de atualizar videos"
duracao: "02:30"
status: transcrita
conteudo_id: 9330
video_id: "4c09a26f-1dce-4473-8fb1-3de6f52f2748"
temas: []
---

# Testar manualmente a api de atualizar videos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Teste manual API videos](f338-m35-teste-manual-api-videos.md)

← [Corrigir bug de enums no banco de dados mysql](../m35-teste-manual-api-videos/f338-m35-a05-corrigir-bug-de-enums-no-banco-de-dados-mysql.md) · [Testar manualmente a api de deletar videos](../m35-teste-manual-api-videos/f338-m35-a07-testar-manualmente-a-api-de-deletar-videos.md) →

## Transcrição

**[00:00]** Então agora o nosso próximo teste manual é justamente o nosso teste de update. Então eu venho aqui no nosso update e vamos testar isso. Eu vou deixar exatamente como está. Se eu pegar aqui um vídeo que existe. Vou pegar esse daqui. Esse daqui. Deixa eu pegar um outro aqui, qualquer um outro. Vou pegar aqui um da page 1. Só pra gente testar mesmo. Esse primeiro. Vou pegar o ID dele. Vem aqui no nosso patch. No body está passando apenas o title. Está faltando informações. Então ele vai dar erro. Vejo que está faltando a description. Então vamos passar a description. Description. Desc. Vamos ver se na atualização está funcionando certinho.

**[00:45]** E eu preciso passar esses IDs. Aí pra facilitar vem aqui no nosso post. E copia aqui os IDs que eu preciso passar. Que são IDs válidos que a gente já fez o teste antes. Ok. Manda enviar. E vamos ver se vai atualizar. Atualizou com sucesso. Vou listar aqui de novo. Agora esse cara tem que ter o nome de teste 1. Ele ordenou aqui, mas enfim. Se eu tentar ver agora o registro. Agora a gente vai fazer o próximo teste. Que eu quero ver um registro específico. Então. Aqui tem o nosso list vídeo. É o que lista todos os vídeos. Não tem problema. Deixa eu pegar esse vídeo aqui. O que a gente acabou de atualizar. E deixa eu tentar ver o ID dele. O ID dele é B2.

**[01:32]** A gente tem o B2 aqui. O B2 tem em algum outro lugar. Enfim. Vamos ver aqui. 0B2. Aí. Eu vejo que o B2 atualizou com sucesso. Então com isso a gente viu que a nossa opção de update está funcionando com sucesso. Inclusive. Eu não fiz esse teste aqui, mas você pode. Enviar aqui com o. FormData. E no caso. Enviar também o file. E verificar também o processo de atualização. Você vai ver que vai atualizar com sucesso. Agora inclusive você pode. Como esse processo de update. Ele enviou o arquivo já para a nuvem. Inclusive quando você fizer esse teste manual. E você já está estando em produção. Aí você pode, por exemplo. Por que que está enviando para a produção? Porque lá nossas variáveis de ambiente estão acertadas para a produção. Você pode colocar para local. Não tem problema. Você economiza recursos e tudo mais.

**[02:17]** Mas enfim. Então agora você pode. Eu deixei como tarefa de casa. Para que você faça esse teste também. Com arquivos. Você vai ver que vai funcionar. E funcionar com sucesso. Então esse processo também é importante. Então é isso aí. E bora para a próxima aula.

---

← [Corrigir bug de enums no banco de dados mysql](../m35-teste-manual-api-videos/f338-m35-a05-corrigir-bug-de-enums-no-banco-de-dados-mysql.md) · [Testar manualmente a api de deletar videos](../m35-teste-manual-api-videos/f338-m35-a07-testar-manualmente-a-api-de-deletar-videos.md) →
