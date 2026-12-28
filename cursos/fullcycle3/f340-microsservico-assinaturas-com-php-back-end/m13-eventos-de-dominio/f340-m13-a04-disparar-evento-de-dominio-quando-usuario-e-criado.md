---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Eventos de Domínio"
aula: 4
titulo: "Disparar evento de domínio quando usuário e criado"
duracao: "05:05"
status: transcrita
conteudo_id: 13484
video_id: "9e4ddf13-e381-4cc8-b575-95465e617682"
temas: []
---

# Disparar evento de domínio quando usuário e criado

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Eventos de Domínio](f340-m13-eventos-de-dominio.md)

← [Definido a interface de evento de domínio e na aplicação](../m13-eventos-de-dominio/f340-m13-a03-definido-a-interface-de-evento-de-dominio-e-na.md) · [Disparar evento na camada de infra laravel](../m13-eventos-de-dominio/f340-m13-a05-disparar-evento-na-camada-de-infra-laravel.md) →

## Transcrição

**[00:00]** então agora a gente vai efetivamente disparar o evento quando o usuário é criado então vamos lá no nosso use case vou mudar algo aqui que eu acho que vai ficar melhor porque eu simplesmente deixei com o nome de UserEvent essa implementação eu vou deixar com o nome bem coerente, então UserCreated novamente eu volto para o nome antigo para ser bem específico, porque eventualmente a gente pode ter vários UserEvents então vai ficar bem confuso com nomes distintos deixa eu só mudar isso aqui beleza, então UserCreatedEvent ficou mais conciso, mais coerente e agora a gente vai disparar esse evento do domínio a partir do nosso application dentro de UserApplication a gente já tem aqui o nosso use case de criação de um novo usuário então temos aqui o nosso CreateUseCase e vamos ver como que ele está aqui o insert basicamente acontece nesse momento eu posso colocar isso aqui dentro de um trycatch aí o trycatch pode capturar essa sessão e disparar uma sessão específica faço um rollback também, porque aí a gente poderia também algo que eu mostrei lá no primeiro microserviço que vale a pena você ver sobre transactions, então se eventualmente tem um erro no momento de disparar a nossa transação eu consigo fazer um rollback desse insert e deixar subir a nossa sessão é algo extremamente possível

**[01:42]** que eu mostrei lá você pode ver que o grande ponto é esse aqui rollback insert eu poderia fazer isso beleza, então uma vez que eu inserir o nosso ente de usuário eu posso vir aqui e disparar o nosso evento para disparar o evento eu preciso colocar no consultor desse cara aqui eu vou ter o nosso interface daqui qual que é a interface que a gente define aqui? UserManagerInterface então eu pego o nosso UserManagerInterface pode usar event ou event user certo a gente tem o nosso evento e agora que a gente tem o nosso evento eu posso fazer isso aqui user, a gente tem agora o dispatch que é o método que a gente criou lá, e aqui a gente passa um objeto nesse objeto aqui, eu podia até ter definido uma interface bonitinha, eu faço um new, agora a gente vai aqui no nosso create nosso evento do domínio user createdEvent, e aqui a gente passa a entidade

**[03:22]** no consultor desse cara basicamente é isso, e aqui no dispatch como eu disse a gente define um objeto genérico, mas eu poderia sim ter definido aqui, desse cara uma interface, seria super válido, porque por exemplo só pra gente recapitular aqui deixa eu pegar aqui, temos esse cara estendido aqui, beleza, e aqui a gente define um objeto mas se eu quisesse ter definido aqui a interface do domínio, poderia ser também a gente molde são muitos nomes mainEvent mainInterface que eu posso chamar até de event, funciona tudo normal como aqui é algo genérico, tá tudo certo e funciona tudo normal, e a gente deixou um tipo mais rico nada quebrou, então com isso, ou seja, quando dispara aqui o nosso evento, quando eu crio um usuário, a gente dispara um evento pra falar que esse usuário foi criado, utilizando o evento de domínio e na parte do domínio da nossa aplicação, tá tudo feito talvez faltaria aqui só a gente trabalhar com a questão de transaction também que eu mostrei lá no primeiro microserviço, acho que vale a pena caso você queira ver essas questões eu mostrei como faz isso lá, e basicamente é isso veja que é algo complexo no sentido de ter muitos relacionamentos entre as classes mas uma vez que está feito, agora é simplesmente reaproveitar esses eventos e

**[05:02]** disparar sempre que for necessário, isso aí e bora continuar

---

← [Definido a interface de evento de domínio e na aplicação](../m13-eventos-de-dominio/f340-m13-a03-definido-a-interface-de-evento-de-dominio-e-na.md) · [Disparar evento na camada de infra laravel](../m13-eventos-de-dominio/f340-m13-a05-disparar-evento-na-camada-de-infra-laravel.md) →
