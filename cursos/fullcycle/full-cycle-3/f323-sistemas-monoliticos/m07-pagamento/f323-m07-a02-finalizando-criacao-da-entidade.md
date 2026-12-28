---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Pagamento"
aula: 2
titulo: "Finalizando criação da entidade"
duracao: "03:32"
status: transcrita
conteudo_id: 8744
video_id: "405f6fc4-2028-4492-8c02-ede96ec0fbc4"
temas: []
---

# Finalizando criação da entidade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Pagamento](f323-m07-pagamento.md)

← [Iniciando com Payment](../m07-pagamento/f323-m07-a01-iniciando-com-payment.md) · [Desenvolvendo UseCase de ProcessPayment](../m07-pagamento/f323-m07-a03-desenvolvendo-usecase-de-processpayment.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente iniciou essa entidade, mas eu cometi um erro gigantesco. Na realidade é um erro de VS Code, se você olhar aqui o meu payment, ele está dentro de Shared, então o que eu vou fazer, eu vou arrastar ele para Modules, tá? Então foi uma besteirinha que eu fiz, eu vou deixar ele claro aqui pra vocês, somente para não dar ruim, tá? Legal? E deu tudo certo, o VS Code se virou aqui pra gente, tá? Então somente pra não gerar nenhuma confusão, principalmente se você percebeu que a gente acabou fazendo isso. Bom, existe algumas coisas aqui que são simples, mas eu gostaria de validar, tá? Eu vou colocar um validate aqui, que é o seguinte ponto, if this amount menor que zero, ó, exatamente isso, meu copilot me ajudou, tá? O amount, ele tem que ser maior que zero, e aqui em cima eu vou rodar um dis.validate aqui pra gente, só pra ele retornar um erro aqui pra gente, legal? Se eu quiser aprovar um pagamento, eu vou criar um método chamado de approve, que ele vai falar que o pagamento é approve, se eu quiser decline, de payment, então vou colocar decline, legal? Onde o payment é decline, e agora galera, eu vou criar uma regra de negócio aqui, somente para que nós tenhamos alguma lógica para aprovar ou reprovar um pagamento, legal? Qual é a minha lógica aqui, tá? Se o pagamento, o valor dele, for maior ou igual a 100, legal? Eu vou aprovar, se for menor que 100, eu vou

**[01:43]** declinar todo mundo. Por que que eu tô dizendo isso, galera? Porque a gente precisa de uma regra, e como a gente obviamente não vai conectar com uma gate externa, ou qualquer coisa desse tipo, eu preciso que a minha aplicação ela aprove de alguma forma, entendeu? Então eu vou fazer dessa forma, legal? Então eu vou criar um método aqui chamado process, legal? O process retorna void e a gente vai fazer o seguinte, simplesmente eu vou fazer o seguinte, if this.amount for maior ou igual a 100, legal? Eu vou dar um approve, se não, eu vou dar um decline, basicamente é isso que eu tô fazendo, legal? Então a gente consegue fazer esse cara. E agora eu vou pegar um get amount, um get status e um get order id, tá? Então o get amount vai retornar um number, get order id e um get status aqui pra gente.

**[02:42]** Então com isso aqui, galera, a gente já consegue ter a nossa transação bonitinha pra gente conseguir trabalhar, legal? Recomendo inclusive você testar esses caras aqui, tá? Vamos fazer uma parada dessa, legal? Então isso aí é extremamente importante, nós já temos aqui a nossa camadinha de domínio e em seguida nós vamos pra onde? Para use case, é isso mesmo. E o use case que nós vamos ter no final das contas é o nosso process payment, tá? Que é pra gente conseguir processar o pagamento, vai ser o único, né? O único use case que a gente vai trabalhar. Então a gente vai fazer isso no nosso próximo vídeo.

---

← [Iniciando com Payment](../m07-pagamento/f323-m07-a01-iniciando-com-payment.md) · [Desenvolvendo UseCase de ProcessPayment](../m07-pagamento/f323-m07-a03-desenvolvendo-usecase-de-processpayment.md) →
