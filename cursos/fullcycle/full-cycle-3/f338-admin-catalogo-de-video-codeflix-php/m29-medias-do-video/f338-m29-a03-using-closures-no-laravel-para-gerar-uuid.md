---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Medias do vídeo"
aula: 3
titulo: "Using closures no laravel para gerar uuid"
duracao: "03:34"
status: transcrita
conteudo_id: 8909
video_id: "7926cce2-cff1-4457-b6d5-37f6255e2e12"
temas: []
---

# Using closures no laravel para gerar uuid

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Medias do vídeo](f338-m29-medias-do-video.md)

← [Teste unitário do model media](../m29-medias-do-video/f338-m29-a02-teste-unitario-do-model-media.md) · [Criar trait para gerar uuid no laravel](../m29-medias-do-video/f338-m29-a04-criar-trait-para-gerar-uuid-no-laravel.md) →

## Transcrição

**[00:00]** Embora eu não gosto de trazer a ideia de pegar a documentação e mostrar algo diretamente na documentação, porque isso normalmente gera alguns hates, porque a pessoa fala, eu consigo ler a documentação, mas aqui neste caso em específico eu realmente preciso fazer isso. Por quê? Para o nosso modo lá, para gerar o ID dele, para quando ele for inserir o ID, porque ele não vai inserir automaticamente, a gente desabilitou ali aquela inserção incremente dele, que é o que faz sentido, para colocar aquele ID. Então agora, o que eu preciso fazer? Neste caso, a gente vai precisar, então, gerar esse ID, que eu não criei, no caso vai ser um ID do tipo ID, e para fazer isso, a melhor solução, uma das melhores soluções, a gente vai precisar de um Observer, vai ter que utilizar outras opções, mas a mais fácil aqui para a gente é trabalhar com um escopo, então eu vou criar aqui um escopo, aí você tem um escopo global, então eu vou achar aqui um escopo, um desenho na documentação, e também isso porque a documentação nesse ponto aqui era importante, porque as vezes isso aqui muda de versão para versão, as vezes você está vendo a versão 16 do Laravel, então isso aqui pode mudar.

**[01:03]** Nós temos isso aqui, aplicando o global escopos, o que eu preciso é esse daqui, o anônimo, deixa eu achar aqui, vamos ver aqui, esse de eventos, nem é escopo, falei errado, sou sorry. Esse daqui, a gente vai pegar os eventos do módulo, então eu vou copiar aqui, usando Clousers, então eu vou copiar exatamente como está aqui, é bem simples, não vão trouxer, e aqui no nosso código, venha no nosso módulo mídia, e eu vou implementar isso aqui por enquanto, vou vir aqui embaixo e implementar esse método, ou seja, eu estou reescrevendo um método estático, Bolted, por isso que eu estou colocando aqui, peguei da documentação, porque pode mudar esse nome, e em versões anteriores do Laravel eu não lembro exatamente qual, esse método se chamava simplesmente Bolted, esse ed, aqui eu vou pegar um evento, que no caso está pegando um evento de created, ou seja, depois que criar uma mídia, no caso eu quero pegar antes de criar, então eu vou pegar um evento de creating, antes de criar uma mídia, ele vai passar aqui, vou chamar de módulo, mídia, qualquer nome que você quiser, vou deixar como módulo para ficar bem genérico, e agora o que a gente faz?

**[02:21]** Eu vou pegar o nosso módulo, e eu falo assim, olha, para a coluna id, eu vou colocar um valor o id, então como que eu gero um valor o id? Posso utilizar o str do Laravel, aqui ele nunca consegue importar para mim, vou importando manualmente, não tem problema, também de iluminate, iluminate, suporte, suporte, não original, str, perfeito, importei esse cara, e ele já gera para mim o id before, então um dos helpers que ele tem aqui, é esse daqui, ele vai gerar um id before para mim, que é exatamente o que eu preciso, é o que realmente a gente precisa aqui, veja que eu já utilizei aquele package, está tudo bonitinho, está tudo perfeito aqui, exatamente como a gente precisa, então antes de criar, no caso aqui, um mídia, automaticamente ele vai colocar para a coluna id, um id, perfeito, resolveu todos os nossos problemas, então se eu tento criar um mídia, aí eu já posso utilizar um upgrade, posso criar um mídia através do nosso próprio thinker, tanto faz, mas a ideia é essa daqui, isso aqui já vai funcionar e pode confiar em mim que vai funcionar, depois a gente vai fazer o test através dos próprios testes, mas é isso.

---

← [Teste unitário do model media](../m29-medias-do-video/f338-m29-a02-teste-unitario-do-model-media.md) · [Criar trait para gerar uuid no laravel](../m29-medias-do-video/f338-m29-a04-criar-trait-para-gerar-uuid-no-laravel.md) →
