---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Arquitetura Multitenant"
modulo: "Projeto: Arquitetando um app multi-tenant"
aula: 18
titulo: "Testes de Consumers"
duracao: "02:34"
status: transcrita
conteudo_id: 17626
video_id: "fd128986-45e0-4767-b28e-b3224bcb4b6a"
temas: []
---

# Testes de Consumers

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Arquitetura Multitenant](../f416-arquitetura-multitenant.md) › [Projeto: Arquitetando um app multi-tenant](f416-m09-projeto-arquitetando-um-app-multi-tenant.md)

← [Testes de Controllers](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a17-testes-de-controllers.md) · [Build da imagem do backend e monitorando traces com Jaeger](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a19-build-da-imagem-do-backend-e-monitorando-traces.md) →

## Transcrição

**[00:00]** Olá, pessoal, tudo bem? Vamos agora para a nossa última aula referente a testes, tá? Vamos falar agora de teste de consumidores. Nós também temos um arquivo ali que inicializa o consumidor, que inicializa a base de teste, como eu expliquei na aula de testes de controladores, ou seja, vou subir ali configurações e o mínimo necessário para ele poder validar a aplicação. Eu subo ali, mando, ó, pode rodar todos os testes e vou lá para o consumidor. Então, aqui no teste consumer, vou pegar o consumer aqui para a gente ver, cadê ele? Cadê, cadê, cadê? Então está aqui o consumidor. Eu testo ali o método construtor, digo a fila que espero é essa, eu faço a chamada do método construtor e valido tudo, e agora eu vou para o consume aqui. Então vamos lá. A mensagem que eu recebi é essa. O provider message que vem ali, está vendo? Eu digo que no Authentication Context pode vir qualquer tenant, qualquer usuário, e a mensagem que vai vir aqui neste carinha é essa. A mensagem final toda que eu vou receber é este carinha aqui, a task description tenant, ou seja, é a mensagem, este carinha aqui, e começa ali. Começa o mock, o controlador do mock, e eu vou começar a testar o primeiro erro aqui. Se me retorna um erro no momento do decode e validação da mensagem, eu espero um erro assim, está vendo? Eu não vou chamar o caso de uso, que é o legal, o caso de uso é chamado aqui embaixo.

**[01:24]** Quando acontecer um erro no caso de uso, o que é que eu faço? Eu moque o erro em execute, digo para o mock que você vai retornar o erro tal, e eu devo retornar esse erro também aqui no meu consumidor, tá bom? E caso tudo aconteça com sucesso, eu vou aqui em mock task history, digo que ele retornou nenhum erro, ele conseguiu executar a criação do histórico, ou seja, o nosso consumidor também não retornou nenhum erro. Bem tranquilo, né, pessoal? Vou voltar aqui, só para vocês entenderem novamente aqui e revisar. Ou seja, qual é a mensagem que eu recebi aqui dentro? Ou seja, essa mensagem de Mocha é esse carinha aqui, tá? O provider message. E qual é a mensagem que eu estou enviando aqui? O que eu espero nesse módulo, tá? Então, esse carinha poderia estar aqui dentro também, poderia estar assim. Esse poderia estar aqui.

**[02:18]** mas decidi separar para ficar organizadinho bloco por bloco. Inicializo o controlador de mock, faço a injeção do mock e faço os testes de todos os cenários. Pessoal, segue a mesma linha de raciocínio, bem tranquilo também. Vamos lá e te vejo na próxima aula.

---

← [Testes de Controllers](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a17-testes-de-controllers.md) · [Build da imagem do backend e monitorando traces com Jaeger](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a19-build-da-imagem-do-backend-e-monitorando-traces.md) →
