---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Eventos de Domínio"
aula: 5
titulo: "Disparar evento na camada de infra laravel"
duracao: "09:09"
status: transcrita
conteudo_id: 13485
video_id: "c9579c3a-b629-43ed-90b9-be8b0486de15"
temas: []
---

# Disparar evento na camada de infra laravel

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Eventos de Domínio](f340-m13-eventos-de-dominio.md)

← [Disparar evento de domínio quando usuário e criado](../m13-eventos-de-dominio/f340-m13-a04-disparar-evento-de-dominio-quando-usuario-e-criado.md) · [Definir ação do listener do evento de criação de um novo usuário](../m13-eventos-de-dominio/f340-m13-a06-definir-acao-do-listener-do-evento-de-criacao-de.md) →

## Transcrição

**[00:00]** então agora a gente vai fazer a implementação da nossa camada de info para isso eu vou acessar meu container, docker-compose, exec, app, cache beleza, vou criar aqui um novo evento, phpArts, make.avant o ponto importante é criar esse evento, aqui dentro, se a gente olhar estamos dentro do source, core, vamos ver aqui, a gente tem o nosso user aplication, temos a nossa interface, que é essa aqui, eu chamei de user-event-manager-interface e ela ficou genérica, se eu quiser falar de esperar um evento, ou seja, interfaces para cada evento que eu vou disparar, eu posso, por exemplo, se eu quiser falar assim eu vou chamar esse cara aqui de user-created-event eu posso, em vez de ser user-manager, eu posso ser user-created-event tá certo, só que isso aqui já quebrou outra coisa aqui vem o nosso useCase, agora aqui já é um user e aqui já é um user user-created só para ser mais específico, se eu for tendo vários eventos, aí eu posso criar uma interface para cada evento, em vez de ser tão genérico nome aqui, sector rename, name, event, application

**[01:45]** maravilha, então deixei mais claro o que esse evento aqui significa, certo? então agora eu venho aqui e crio o nosso evento, o evento em si, eu posso ter vários eventos, eu chamo esse evento de user-created-event, agora aqui já é a implementação eu venho aqui, aqui é o nosso evento criado bonitinho, user-created-event e o que a gente muda nesse cara, nesse user-created-event? ele não vai seguir essa nomenclatura aqui, certo? aqui ele vai implementar aquela interface nossa, que é o nosso, aquela que a gente acabou de nomear que é o nosso user-created-event, que vem lá da nossa interface, ele precisa ter um methodpath tudo isso daqui, o que ele precisa ter?

**[02:52]** vou abrir aqui user-created-event, deixa eu ver aqui, acho que compartilhei errado tá certo, user-created-event interface, ele implementa a nossa event manager e nele precisa ter um methodpath, vou copiar aqui e vamos implementar o nosso evento tem uma interface, vou remover tudo aqui que eu não vou utilizando, deixar esse evento mais genérico possível, ele já é a implementação daquele cara lá, beleza? aqui eu recebo o evento e no evento aqui, eu faço um event, para separar um evento, como a gente separa um evento no larvo e o nome do evento, simples assim, veja que ficou bem didático, aqui a gente recebe o próprio evento do domínio, a própria action ali, que é para ele separar, beleza? aqui tá feito, aí depois eu posso simplesmente associar vários listeners a esse evento, que seja por exemplo, integrar com o cloak, e por aí vai, então por exemplo, vou fazer isso aqui, vou criar um listener, e vou chamar aqui de patch-user-in-cloak beleza, nosso listener está criado, eu podia ter falado para o evento que ele está relacionado ele passou um objeto genérico, mas eu poderia associar ele a um evento

**[04:36]** ele poderia ser um próprio evento do domínio eu passo aqui um "-event", por enquanto eu passo esse cara aqui mesmo, o nosso event sendo user rated event pronto, o listener está criado, depois a gente pode trabalhar nesse listener para fazer alguma ação aqui tá ok, beleza? e agora o que eu preciso fazer? eu vou fazer o bind, se a gente tiver que utilizar nessa interface aqui, eu coloco esse cara, porque lá no nosso use case de create-user-use-case, veja que aqui a gente está utilizando essa interface, que é a mesma que a gente implementou ali, a mesma que a gente implementou aqui, então para onde a gente estiver utilizando essa interface, na realidade utiliza esse carinha aqui, basicamente isso, vamos ver que o nosso app-service-provider, deixa eu ver, acho que eu criei um service-provider só para fazer isso né me chama de repostor, então como eu deixei um nome genérico, eu vou fazer esse cara aqui, faço um this-singleton, this-app-singleton, então onde tiver utilizando a nossa interface, user-event-interface eu quero colocar a nossa função real, sendo o nosso video-created-event, deixa eu ver se é esse nome mesmo user, pode confundir, user-created-event, é o nosso evento aqui da nossa camada de infra

**[06:18]** pronto, então ele já faz essa inversão de dependência exatamente como a gente precisa beleza, então aqui está tudo certo, ele vai disparar o evento, ok é que o evento que vai disparar vai ser o evento lá do nosso domínio, dependendo desse cara aqui eu vou testar agora, eu preciso acionar ele com o evento do domínio, o nosso user-created por ora aqui, vamos simplesmente fazer um log, debug, add user em click-cloak esse click-cloak está escrito certo aqui?

**[07:09]** estava errado, beleza, vou renomear aqui click-cloak e aqui estamos registrando o log, deixa eu abrir com o nosso arquivo de log do larval.larval.log vou abrir ele aqui, beta.dent.storage, logs, não tem nenhum log ainda, beleza vamos ver como está o nosso stack de log, não tem nenhuma surpresa ainda, vamos ver pra frente vamos ver aqui, dentro de config, login, log está mandando para o stack, vamos ver o nosso .env e o tag é de logchannel, nosso logchannel está mandando para o stack, perfeito quando manda para o stack eu posso mandar para mais de um lugar, então o stack está mandando aqui save stack e simplesmente mandando para single, aqui eu podia colocar mais channels, então coloco virgula e vários channels no caso mandou para single, vai mandar para logs.larval.log, então vai criar um arquivo larval.log com os logs beleza, é isso que a gente precisa aí depois a gente corre só essa questão desse listing aqui, para verificar se o bind ficou certinho, mas só para testar aqui, eu vou dar um php artisan test, vamos ver se todos os testes estão rodando, se não quebrou nada

**[09:00]** perfeito, então está tudo passando e depois a gente valida com detalhes para verificar se está lançando ou não o nosso evento então é isso aí e bora continuar

---

← [Disparar evento de domínio quando usuário e criado](../m13-eventos-de-dominio/f340-m13-a04-disparar-evento-de-dominio-quando-usuario-e-criado.md) · [Definir ação do listener do evento de criação de um novo usuário](../m13-eventos-de-dominio/f340-m13-a06-definir-acao-do-listener-do-evento-de-criacao-de.md) →
