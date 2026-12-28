---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "API - Interface Adapters"
aula: 34
titulo: "Adaptando o endpoint list para usar snake case"
duracao: "05:12"
status: transcrita
conteudo_id: 8194
video_id: "83a9d380-9406-4fd0-916b-a8a85b640331"
temas: []
---

# Adaptando o endpoint list para usar snake case

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [API - Interface Adapters](f336-m06-api-interface-adapters.md)

← [Configurar o endpoint para o novo contrato](../m06-api-interface-adapters/f336-m06-a33-configurar-o-endpoint-para-o-novo-contrato.md) · [Criando primeiro teste com o novo padrão de response com data](../m06-api-interface-adapters/f336-m06-a35-criando-primeiro-teste-com-o-novo-padrao-de.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos, muito bem-vindos a mais uma aula. Nessa aula aqui a gente vai dar prosseguimento aí com a nossa adaptação aí do contrato, dos nossos endpoints para o Snake Case, né? E ali, na última aula, a gente viu que falta um carinha aqui, né? A gente fez ali os nossos naming policies, colocamos a nossa API, né? Se a gente vier aqui no Create, no Post, tá ok. IsActive com IsUnderlineActive, Snake Case, belezinha. Por exemplo, se a gente vier na listagem aqui, no Get, a gente vai ver que o nosso PerPage ainda tá errado, né? Ele tá PerPage CamelCase, a gente não quer que ele seja dessa maneira. E por que que ele tá errado e não deu problema nos nossos testes, né? Nossos testes estão passando. Se a gente for ver aqui o nosso teste do List, quando a gente dá um List, a gente tá usando o nosso Get que recebe um input, né?

**[00:51]** Pra transformar ali na CarryString. Então, se eu for nesse Get, aqui, eu uso o PrepareGetRoute. Esse PrepareGetRoute, a gente tá dando um DefaultSerialize, mas não se está usando aquele DefaultObject. Então, ele tá mandando, por isso que não tá dando erro. Porque lá na API ele tá esperando que seja CamelCase e ele tá mandando, de fato, CamelCase. Então, eu vou alterar esse carinha aqui para o DefaultSerializeOptions. Que aí vai fazer com que ele converta, né? Pra CarryString, porém, as propriedades que ele vai passar na CarryString sejam Snake Case. Então, muito provavelmente, se eu rodar agora o nosso List, que é o carinha que tá em divergência ali ainda, muito provavelmente agora que ele vai mandar Snake Case, vamos ter bastante probleminhas aqui. Vamos ver.

**[01:38]** Esperar ele rodar pra ver se realmente a gente vai ter esses problemas e aí a gente parte pra implementação pra corrigir. Aqui já dá pra ver que deu 20 testes que falharam, né? Ou seja, falhou um monte aqui. Se a gente for ver, ó, o PerPage, eu esperava que fosse 5 e veio 15. Por que veio 15? Porque 15 é o valor default, né? Ou seja, a gente mandou o PerUnderlinePage, ele nem conseguiu achar. Aí ele pegou o valor default que é 15. Ih, não era pra ser o valor default. Beleza? Então, vamos corrigir isso agora aqui na nossa API, né? Ainda aqui, a gente pode ver nos Controllers, aqui no nosso Input. A gente já fez o Input do List aqui até. A gente já fez ele quebrado, né? A gente poderia ter feito ele junto, né? Mas a gente fez quebrado pra gente conseguir fazer essa questão da validação aqui, né?

**[02:23]** Essa questão aqui. Beleza? Porque ele tinha dado aquele programinha. Então, tratado aqui é relativamente fácil, né? Como é esse cara aqui, o meu... o cara que estava no problema, eu posso fazer isso aqui, fromCarrie. E aqui no fromCarrie, eu posso passar um name. E esse name vai ser o nome do nosso objeto, que vai ser PerUnderlinePage. Ok? Então, agora, se eu rodar esse cara aqui, olha só como que vai meu contrato ali no nosso Swagger. Vamos só esperar ele trazer. Já vai abrir. E aí, agora, a gente vai receber ele em page mesmo, né? Separadinho ali pelo underline. Se eu vier aqui no get, agora a gente tem o page, perPage, search, sort, dir. Ou seja, aqui tem outras maneiras de fazer. A gente poderia fazer algumas outras maneiras.

**[03:09]** Criar um naming policy aí, para CarrieString, criar um parâmetro de CarrieString adaptado, né? Ou até criar um modelo próprio aqui para esse cara. Mas, cara, é muito simples. A gente vem aqui, dá o name e matou o problema. Beleza? Então, é assim que a gente vai prosseguir por enquanto. E, por enquanto, não. Na verdade, essa aqui vai ser a solução final já. Assim, a maneira mais prática e que resolve o problema tranquilamente. Então, é assim que a gente procede. Vamos ver se realmente vai resolver o problema. Vamos rodar esse cara. Vamos lá. E, perfeito. Rodou.

**[04:00]** Passou todos os testes, né? Nosso Snake Case aí. A gente está mandando Snake Case, está recebendo Snake Case. Está procedendo certinho, como deve proceder. Então, tudo certo. Resolvemos esse problema também. E o nosso primeiro problema, que era ali dos nossos contratos, como a gente deveria fazer para ter a retrocompatibilidade com a plataforma atual, seria o Snake Case. Matamos, né? A gente já está trabalhando com Snake Case, recebendo Snake Case, devolvendo Snake Case. E isso não está mudando nada internamente no nosso software. A gente continua trabalhando com o Snake Case conforme a gente já trabalhava. A gente só mudou o name policy no controller, usando o nosso NetMVC Core aí, para fazer esse jogadinho aí para a gente de recebe Snake Case, transforma no título normal, trabalha com o título normal, volta o título normal, transforma o título normal no JSON com Snake Case e retorna para o client que está chamando.

**[04:47]** Beleza? Então, bom, fechamos essa parte de adaptar para Snake Case. Na próxima etapa, a gente vai entrar naquele segundo problema que a gente tem ali, aquela segunda adaptação que a gente vai precisar fazer, que é a gente tem que usar mera IDEIRA, né? E não trazer direto o resource no JSON ali como resposta, né? Então, a gente vai fazer isso aí na próxima aula. Beleza? Bom, espero que tenha ajudado aí e até a próxima aula. Abração, hein? Valeu!

---

← [Configurar o endpoint para o novo contrato](../m06-api-interface-adapters/f336-m06-a33-configurar-o-endpoint-para-o-novo-contrato.md) · [Criando primeiro teste com o novo padrão de response com data](../m06-api-interface-adapters/f336-m06-a35-criando-primeiro-teste-com-o-novo-padrao-de.md) →
