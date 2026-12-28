---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Testes de integração casos de uso vídeos"
aula: 13
titulo: "Mudar visibilidade do addids do builder de vídeos"
duracao: "03:30"
status: transcrita
conteudo_id: 9052
video_id: "afaebba3-520e-46bf-800f-b63c18fe62f2"
temas: []
---

# Mudar visibilidade do addids do builder de vídeos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Testes de integração casos de uso vídeos](f338-m31-testes-de-integracao-casos-de-uso-videos.md)

← [Usar base de testes do caso de uso de vídeos de atualização](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a12-usar-base-de-testes-do-caso-de-uso-de-videos-de.md) · [Teste de integração de casos de uso de deletar video](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a14-teste-de-integracao-de-casos-de-uso-de-deletar.md) →

## Transcrição

**[00:00]** Na aula passada a gente pegou um bugzinho aqui, não um bug bem complexo, mas algo que é difícil de a gente pegar quando está desenvolvendo, que é o seguinte, no nosso update, nosso user case de update do vídeo, nosso processo aqui está super correto, por exemplo, a gente pega a entidade do banco, se essa entidade não existir no banco, ou seja, para ser um ID inválido, ele já estoura um exception lá na camada do repositório, sobra esse exception para o nosso domínio, está perfeito, é 5 em C, atualiza as informações que vai atualizar, por exemplo, o que é que a gente pode editar, o que é que a gente muda da nossa entidade, o que é que a gente muda ali da nossa camada de domínio, o título e a descrição, perfeito, vou doer isso, mas eu posso também, sempre, atualizar, pelo menos o nosso front-end de envelhecimento para a gente, ou seja, quem está consumindo essa API tem essa característica, que sempre vai enviar os IDs das categorias, do general dos Query Members, independente se envia, por exemplo, a primeira vez que eu criei um vídeo, coloquei 3 categorias, vamos limitar nosso exemplo a categorias, na segunda vez que eu vou tentar, vou atualizar agora, se eu mando 4 categorias, ele não está fazendo isso, por quê?

**[01:10]** Porque a gente está acertando a nossa entidade aqui no Builder, do jeito que ela já estava no banco, então se lá tinha apenas 3 categorias, agora eu estou enviando 4, vai continuar apenas com as 3, então veja que não vai atualizar esses IDs, porque a forma como a gente fez no nosso Builder aqui, não vai mudar isso, o que a gente precisa fazer? Vou abrir com o nosso Builder, só para mostrar, no nosso Builder, ele tem esse método aqui, addIds, mas, esse método, ele é protegido, então logo, eu não consigo acessar ele fora, então o que a gente pode fazer, eu vou deixar ele como público, não tem problema, isso só para eu conseguir atualizar os IDs diretamente aqui, então agora a gente tem mais um recurso a mais no Builder, agora é que eu pego o nosso Builder, acerto a entidade, exatamente como está no banco, e agora eu vou atualizar nessa entidade, passo em IDs, Builder, Builder, e vou adicionar nossos IDs, passando um input, que tem todos os IDs exatamente como a gente precisa, então com isso agora, já vai resolver para a gente, veja que a solução é simples, para a gente entender é complexo, tem que nos perder de novo, vamos ver agora o que o nosso Use Case vai responder para a gente, vou não controlar o TF, agora sim, veja que ele retorna as categorias, o generous, não de acordo com o que já tinha, mas de acordo agora com o que a gente mandou, então se eu mando 4 categorias, ele vai me dar 4 categorias, porque foi o que ele mandou também para a camada de repositória, agora a gente resolveu um bug, um bugzinho difícil de pegar, sem esse teste de integração a gente não pegaria, e na implementação em si é muito difícil, então vou remover esse debug, vou rodar o

**[02:50]** teste aqui de novo e vamos ver se tem algum erro, CTRL ALT F, e passou, todos os nossos testes passaram com sucesso, para desencarro de conseguidão, CTRL ALT L para rodar todos os nossos testes, vamos ver, tem bastante testes, nossa aplicação está muito boa, o cobertor de testes é muito bom, e olha lá, passou todos os nossos testes e a gente criou aquela dinâmica onde a gente aproveita tanto a implementação geral, final, o nosso update ficou bem simples, porque a gente aproveitou ela tanto para o quadrasto, quanto para a edição, ficou muito simples, é isso aí, e bora para a nossa próxima aula.

---

← [Usar base de testes do caso de uso de vídeos de atualização](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a12-usar-base-de-testes-do-caso-de-uso-de-videos-de.md) · [Teste de integração de casos de uso de deletar video](../m31-testes-de-integracao-casos-de-uso-videos/f338-m31-a14-teste-de-integracao-de-casos-de-uso-de-deletar.md) →
