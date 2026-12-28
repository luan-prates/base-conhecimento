---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Aplicação de Usuário"
aula: 5
titulo: "Implementar repositório de usuário"
duracao: "06:20"
status: transcrita
conteudo_id: 13478
video_id: "6649afa6-2618-42be-b2bf-7067b2d7a658"
temas: []
---

# Implementar repositório de usuário

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Aplicação de Usuário](f340-m12-camada-de-aplicacao-de-usuario.md)

← [Camada de infra de usuário](../m12-camada-de-aplicacao-de-usuario/f340-m12-a04-camada-de-infra-de-usuario.md) · [Teste de integração no caso de uso de usuário](../m12-camada-de-aplicacao-de-usuario/f340-m12-a06-teste-de-integracao-no-caso-de-uso-de-usuario.md) →

## Transcrição

**[00:00]** Então vamos agora implementar o nosso repositório de usuário. Vamos ver item por item aqui. Um pente fino ali. O que a gente tem primeiramente? A gente recebe a entidade de usuário e eu vou prestigiar essa entidade de usuário no banco. Entidades e informações. Aqui está errado, faltam informações. Vamos lá. Aqui a gente tem um módulo. Módulo user. Vou inserir o nome. Informação por informação. Não tem description. Aqui a gente tem o last name. Não tem description. Persistência com description. Nós temos o age. O tipo.

**[00:54]** O tipo eu vou definir agora. O que eu vou usar aqui? Type. Eu não posso pegar simplesmente. É o documento. É o document. Esse tipo aqui. Para me definir ele. Eu verifico aqui. User. Type. É uma instância. CPF VO. Aqui o retorno CPF. O valor do nosso é NULL. Caso contrário o retorno. PNPJ. Beleza. Então se esse cara aqui é uma instância de. CPF.

**[01:40]** Caso contrário o retorno é PNPJ. Versão. Clica ok. O documento. Eu vou pegar esse próprio model. Que eu tenho aqui. Não é um documento. É um endereço. Adress. Page. Agora eu passo aqui o ID. O ID eu não preciso passar. Mas vamos deixar aqui. Vai completando. City. Date. Counter. Tipcode. E por ultimo o Number. Maravilha.

**[02:26]** ID. Seri. Lá no nosso model user. Eu vou deixar persistir o ID. Porque o ID. Quem gera esse ID. É a camada de cima. Minha entidade. Meu model não tem autonomia sobre isso. Aqui eu vou dar um refresh. Por que? Como eu inseri o endereço. Esse cara aqui pode estar desatualizado. Então eu faço o refresh. Ele reatualiza ele. Retorna aqui. Converte. Caso não encontre. All. Eu vou filtrar por.

**[03:12]** Apenas o nome do usuário. Filtrar pelo last name. Tudo ai. Eu girei de mesma coisa. Remover esse filtro aqui. O nosso adapter. Esse padrão aqui da para confundir bem. Se eu posso usar um adapter. E por ai vai. Rotate. Eu não vou retornar NULL. Eu vou instalar uma exceção. Encontrar. Beleza. Vou instalar uma exceção. Caso não encontre. E aqui a gente cria a nossa entidade novamente. A partir do model. Nós temos o nome. Last name.

**[03:58]** Age. Adress. Aqui o nosso adress. É o nosso objeto de valor. Filho. O que está faltando. Parênteses. Vamos lá. Eu tenho um id. O id a gente criou a partir do nosso oid. Deixa eu ver se foi tudo certo. Tá funcionando. Pegou o id do model. Do usuário. Name. Last name. Age. O que está faltando. Temos o name.

**[04:44]** Last name. Age. O endereço. E agora tem aqui o nosso tipo. Aqui eu passo o nosso tipo. Então esse tipo. O negócio é pf. Cpf. O que a gente anunciou. Eu passo um construtor. Nil. Cpf. Eu passo o documento. E o mesmo vai para o cnvj. Nil. Cnvj. Beleza. Aqui está pronto. Agora a gente vem para o nosso headers.

**[05:30]** E como headers tem? Eu tenho street. Não coloquei street. Pronto. Essa é a vantagem de trabalhar com tipos livros. É um pouco mais difícil normalmente cruzar objetos? Sim. Mas perceba que a gente está criando objetos realmente ricos e que a gente valida. Então no momento que eu estou criando um endereço aqui, se esse endereço estiver inválido por qualquer motivo, vai ser uma exceção. Não dá muita segurança para criar testes, para validar os valores aqui. Feito. Está tudo feito. Beleza. Então é isso. Agora eu vou aumentar isso aqui.

**[06:16]** Isso. Bora continuar então.

---

← [Camada de infra de usuário](../m12-camada-de-aplicacao-de-usuario/f340-m12-a04-camada-de-infra-de-usuario.md) · [Teste de integração no caso de uso de usuário](../m12-camada-de-aplicacao-de-usuario/f340-m12-a06-teste-de-integracao-no-caso-de-uso-de-usuario.md) →
