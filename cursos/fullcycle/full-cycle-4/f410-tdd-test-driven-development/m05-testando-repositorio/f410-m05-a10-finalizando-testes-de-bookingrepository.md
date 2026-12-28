---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Testando repositório"
aula: 10
titulo: "Finalizando testes de BookingRepository"
duracao: "04:50"
status: transcrita
conteudo_id: 15085
video_id: "07a89667-e22c-45ee-a1cd-5f9651d200ca"
temas: []
---

# Finalizando testes de BookingRepository

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Testando repositório](f410-m05-testando-repositorio.md)

← [Implementando BookingRepository](../m05-testando-repositorio/f410-m05-a09-implementando-bookingrepository.md) · [Verificando se todos os testes passam](../m05-testando-repositorio/f410-m05-a11-verificando-se-todos-os-testes-passam.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente fez o nosso booking, o principal a operação nossa aqui de salvar uma reserva, deu certo tá? Mas agora eu vou seguir mais ou menos aquela linha que a gente estava fazendo, tá? Que é it deve retornar no ao buscar uma reserva inexistente então, save de booking é booking repository ao buscar uma reserva inexistente. Então, save de booking. Booking repository find by ID 2. Tem que ser nu. Vamos rodar para ver se esse teste passa. Em tese, tem que passar. Maravilha. Passou o nosso teste. Agora, eu quero também fazer algo um pouco diferente. Eu quero atualizar uma reserva por exemplo então isso aí a em tese a gente atualizar não posso atualizar uma reserva mas fazendo um cancelamento dela tá então vou fazer o seguinte só para garantir que está funcionando né então vou duplicar todo esse cara aqui.

**[01:09]** E agora a gente vai fazer o seguinte. Deve salvar uma reserva com sucesso. Fazendo um cancelamento. Posterior. Tá? Então então vamos lá mesmo esquema, a gente tem a property, a gente tem a entidade a gente tem a entidade a gente salva essa propriedade a gente salva o nosso booking tudo bonitinho booking a gente cria salva o nosso booking aqui agora uma vez que eu salvei o meu Booking, eu vou fazer o seguinte. Eu vou dar um Booking.cancel. E essa date que eu vou passar aqui vai ser 2024-12-15 aqui pra mim.

**[02:06]** A data que eu tô botando o cancelamento. E agora, eu vou dar um await booking repository save booking aqui pra mim. E agora, eu vou fazer o seguinte, ó. Updated booking, só pra gente ter certeza aqui, tá? Então, esse updated booking eu vou pra gente ter certeza aqui, tá? Então esse updated booking eu vou dar um find by de 1 e ele não pode ser em branco e o status dele expected get status ele tem que ser cancelado. Se ele for cancelado, é porque o negócio deu certo.

**[02:55]** Então, eu vou rodar esse cara aqui e vamos ver se ele salvou. Maravilha, salvou. Então, a gente está mais tranquilo agora. A gente criou um booking, salvou ele no banco de dados. A gente cancelou usando nossa regra de negócio, ou seja, usando o nosso booking de verdade, a nossa entidade de domínio. A gente passou essa entidade no repositório, ele salvou, a gente buscou e ele trouxe isso aí com status cancelado aqui para a gente. Então, galera, essas são as principais operações que a gente acabou cobrindo pra conseguir salvar e testar esse repositório. Então, aparentemente está ok. Honestamente, vou falar uma coisa aqui pra você. Apesar de a gente ter implementado mais métodos de como cancelar e esses tipos de coisa, esses métodos de teste eles servem esses tipos de coisa, esses métodos de teste, eles servem muito mais como triangulação.

**[03:49]** Por quê? Porque, de uma forma ou de outra, isso aqui que a gente está vendo, tá? São operações que o próprio TypeORM está fazendo. A gente não está aqui para testar o TypeORM, a gente está para testar a nossa implementação de repositório. Porém, aqui tem um ponto que eu vou pedir para você implementar. Porque se tem algum erro que pode dar forte aqui, é esse toDomain e esse toPersistence. Esses caras aqui, sim, deveriam ser testados para que a gente tivesse tá evitar qualquer tipo de erro de mapeamento então esses caras aqui to persistence, os mappers nossos, eles devem ser testados, e é isso aí eu vou deixar com você, fechou?

**[04:40]** galera, terminamos essa implementação aqui desse capítulo, vamos seguir para chegando ao ponto final do nosso curso, vamos nessa

---

← [Implementando BookingRepository](../m05-testando-repositorio/f410-m05-a09-implementando-bookingrepository.md) · [Verificando se todos os testes passam](../m05-testando-repositorio/f410-m05-a11-verificando-se-todos-os-testes-passam.md) →
