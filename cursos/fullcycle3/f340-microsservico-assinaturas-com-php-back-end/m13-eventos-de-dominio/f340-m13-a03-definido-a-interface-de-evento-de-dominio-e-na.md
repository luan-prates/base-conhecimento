---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Eventos de Domínio"
aula: 3
titulo: "Definido a interface de evento de domínio e na aplicação"
duracao: "04:10"
status: transcrita
conteudo_id: 13483
video_id: "64eaf3d9-2393-45d1-b8ea-2a1df11cc925"
temas: []
---

# Definido a interface de evento de domínio e na aplicação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Eventos de Domínio](f340-m13-eventos-de-dominio.md)

← [Definido a interface de evento de domínio e evento de criação de usuário](../m13-eventos-de-dominio/f340-m13-a02-definido-a-interface-de-evento-de-dominio-e.md) · [Disparar evento de domínio quando usuário e criado](../m13-eventos-de-dominio/f340-m13-a04-disparar-evento-de-dominio-quando-usuario-e-criado.md) →

## Transcrição

**[00:00]** Continuando aqui agora o próximo passo a gente vai lá no nosso nosso core novamente porque agora como esse evento vai partir de um use case da nossa camada de application, então precisa definir uma interface para esse application, pra saber qual evento ele vai chamar. É um processo um pouco complexo mas você vai entender aqui na prática então aqui eu vou criar dentro de seedwork a gente não tem nada pra aplicar pra nossa camada de application, então vou criar aqui aqui no mesmo nível de domenio, aqui eu vou chamar de event e aqui eu vou chamar de event interface, por enquanto, depois eu penso melhor interface certo na realidade eu vou chamar de event manager interface perfeito, agora não foi melhor opa, isso aqui não é aqui, é event manager interface e agora sim, o nível que eu certinho também e vamos definir ele, então, vai ficar dentro de namespace agora que não é mais domain, aqui tá dentro e nem é específico só desse cara, vou arrumar aqui, então, benchcore, seedwork, não é domain, aqui é de application perfeito temos a nossa interface, event manager interface e veja o que eles sugeriram aqui

**[01:43]** deixa eu só dar um CTRL B, aqui no Dispatch, a gente vai definir a implementação do Dispatch ou seja, a ação de disparar o evento, e aqui eu vou chamar de um objeto genérico ou seja, qual os dados, o objeto em si que eu estou disparando nesse evento, isso vai ser bem importante depois pra gente, beleza, então essa é a nossa interface genérica e agora o que a gente faz, defini uma interface genérica, agora a gente vai fazer a nossa interface do próprio recurso em si, ou seja, a gente vai vir aqui dentro de user, dentro de application, e dentro eu vou criar uma nova interface, específica desse cara aqui então, vou criar aqui um interfaces, e aqui dentro eu crio, por exemplo, um user event, ou user created interface ok vamos definir o namespace dele, deixa eu ver se é completo pra mim, namespace, user, for user aqui não é domain, a gente está dentro de application applications, interfaces, vamos nome dessa interface, user created interface ela basicamente, o que ela vai fazer, ela só vai implementar aquela interface que a gente acabou de criar então, implementa a nossa event-managed-interface event no caso, extent basicamente, ela é isso, eu não preciso recriar a roda porque ela já tem toda a

**[03:28]** implementação que eu preciso, user created interface aqui, se eu quiser dar um nome mais coerente, por exemplo, posso deixar conforme eu disse aqui mas se eu quiser deixar um user-managed-interface, pode ser também eu vejo mais a comunidade utilizar esse padrão aqui, então eu vou seguir nessa linha então, user-managed-interface, para separar os eventos dessa camada beleza, então, aqui está pronto e por hora que a gente precisa, para não ficar confuso, a gente tem que fazer bem baby steps então, vou parar por aqui e a gente continua na nossa próxima aula então, é isso aí e bora continuar

---

← [Definido a interface de evento de domínio e evento de criação de usuário](../m13-eventos-de-dominio/f340-m13-a02-definido-a-interface-de-evento-de-dominio-e.md) · [Disparar evento de domínio quando usuário e criado](../m13-eventos-de-dominio/f340-m13-a04-disparar-evento-de-dominio-quando-usuario-e-criado.md) →
