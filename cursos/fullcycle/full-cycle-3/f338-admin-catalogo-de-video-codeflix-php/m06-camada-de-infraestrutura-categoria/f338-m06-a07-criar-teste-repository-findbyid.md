---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Camada de infraestrutura categoria"
aula: 7
titulo: "Criar teste repository findbyid"
duracao: "11:43"
status: transcrita
conteudo_id: 7733
video_id: "e0d11190-c696-4fbf-9bff-5e7f5ae0c993"
temas: []
---

# Criar teste repository findbyid

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Camada de infraestrutura categoria](f338-m06-camada-de-infraestrutura-categoria.md)

← [Implementar repository de categoria inserir](../m06-camada-de-infraestrutura-categoria/f338-m06-a06-implementar-repository-de-categoria-inserir.md) · [Implementar repository findbyid](../m06-camada-de-infraestrutura-categoria/f338-m06-a08-implementar-repository-findbyid.md) →

## Transcrição

**[00:00]** Vamos continuar então nossos testes aqui, primeiramente fazendo o teste, depois fazendo a implementação baseada no teste, para seguir todo o ciclo de TBD, então vou abrir aqui a nossa interface, para ver qual é o próximo item que eu vou verificar, na verdade é o nosso arquivo degore repositor interface, e nós vamos testar esse findById, ok, vamos lá na escada, então vou abrir o nosso teste, já temos o teste aqui, então está dentro de testes, feature, app, repositor, eloquentia, mesmo namespace, ah, antes de continuar, algo que eu vou fazer aqui é interessante, a gente já fez o tempo todo isso aqui, para não repetir isso em todos os nossos métodos aqui, o que nós podemos fazer?

**[00:46]** Vamos utilizar o reescrever, vamos lá, setUp, depois eu vejo por que, eu passo um parent, setUp, certo, vamos ver se pode me ajudar a completar aqui, testkeys, e ele é protected, e a assinatura dele é void, essa é a assinatura, agora sim, então aqui nesse ar, toda vez que ele ir para o construtor do teste, então toda vez que passa para o teste, ele automaticamente vai passar aqui, então a gente pode pegar essa lógica aqui, e joga para cá, só que eu vou criar aqui esse atributo, e aqui eu passo disRepositor, e onde a gente vai escolher o repositor, a gente já tem a instância nova, certinho, sem ter que ficar repetindo isso, perfeito, então veja que não é enxugado nisso aqui, e todos a gente já tem agora o nosso disRepositor, já injetando aqui no próprio construtor o model e tudo mais, perfeito, se quiser conferir, ctrl, cr, opa, deu um errinho, importante, foi porque a parada repositor não foi encontrada, aqui, ctrl, cr novamente, passou, ctrl, j para fechar, e bora continuar,

**[02:39]** então agora vamos criar o teste, que é justamente este, findById, sempre com o prefixo teste, ok, então veja, eu preciso passar a string com o id da categoria, então para passar o id da categoria, eu preciso inserir primeiramente uma categoria, e agora o que que entra, para mim conseguir inserir a categoria, eu posso pegar o nosso próprio model, do eloquent e fazer esse insert, mas o ideal é a gente trabalhar, depois a gente vai precisar muito disso, com a vector, vou criar uma vector para inserir esses dados para a gente, vou deixar o nome ctrl, j, vou aplicar um terminal novo, e vou criar uma vector, vou pegar p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p,

**[04:39]** p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p,

**[07:39]** p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p,

**[09:39]** p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p,

**[11:29]** p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p, p,

---

← [Implementar repository de categoria inserir](../m06-camada-de-infraestrutura-categoria/f338-m06-a06-implementar-repository-de-categoria-inserir.md) · [Implementar repository findbyid](../m06-camada-de-infraestrutura-categoria/f338-m06-a08-implementar-repository-findbyid.md) →
