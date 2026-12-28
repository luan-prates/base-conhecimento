---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Testes avançados: Padrões, tipos e ferramentas"
modulo: "Teste de carga e estresse"
aula: 6
titulo: "Checks"
duracao: "05:30"
status: transcrita
conteudo_id: 16057
video_id: "51e33482-f408-4f8d-8c97-4e091be426bf"
temas: []
---

# Checks

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Testes avançados: Padrões, tipos e ferramentas](../f411-testes-avancados-padroes-tipos-e-ferramentas.md) › [Teste de carga e estresse](f411-m06-teste-de-carga-e-estresse.md)

← [Stages](../m06-teste-de-carga-e-estresse/f411-m06-a05-stages.md) · [Setup e Teardown](../m06-teste-de-carga-e-estresse/f411-m06-a07-setup-e-teardown.md) →

## Transcrição

**[00:00]** Na nossa API, o parâmetro Customer ID é obrigatório. Se nós não informarmos esse parâmetro, nós receberemos um status de erro. Porém, eu gostaria de simular exatamente esse cenário. Eu vou remover aqui o Customer ID. E eu vou também colocar aqui somente um stage para nós executarmos esses testes de forma mais rápida. Então, vamos rodar aqui os nossos testes para nós entendermos o que acontece quando nós temos um status de erro no retorno da nossa API. Execução finalizada, agora nós podemos conferir as nossas métricas. Observe que nós temos aqui 1.543 requisições, uma média de 1.98, o mínimo foi 321 microsegundos, se eu não me engano. A mediana é de 1.16 milissegundos e nós temos aqui o máximo que foi 19.64.

**[00:48]** Temos também as métricas de percentis, mas observe que não é muito fácil nós percebermos que as nossas requisições falharam. Nós temos aqui a métrica de requisições que falharam de 100%. Porém, somente batendo o olho, nós não conseguimos identificar isso. Até porque nós podemos simular cenários em que a nossa API está retornando status de erro. Então, para aquele cenário, para o contexto daquele cenário específico, nós esperamos que haja, de fato, aquele retorno de erro. Porém, nós precisaríamos de uma forma de garantir que o cenário que nós estamos testando é de fato o cenário que nós queríamos testar. Então nós queremos garantir que esse cenário aqui seja um cenário de sucesso. Então todas as requisições, elas precisam retornar no status 200, por exemplo.

**[01:36]** Uma outra coisa também que nós gostaríamos aqui, seria garantirmos nós fazermos chamadas somente para customers que existem, para clientes que existem que tenham pedidos. O que não faz sentido eu colocar aqui customer ID e colocar aqui um valor, por exemplo, de um ID que não existe lá no nosso banco de dados. Vai retornar simplesmente uma lista vazia. E eu não queria isso. Eu queria simular um cenário mais real de usuários que de fato possuem pedidos. Então nós conseguimos utilizar aqui os cheques, os cheques nos permitem aí fazer verificações que serão exibidas aqui de uma forma mais destacada no nosso relatório. Então vamos lá, vamos aprender aqui a partir da prática, a partir dos próprios exemplos. Então nós aqui vamos utilizar esse cheque, mas primeiro nós precisamos capturar a resposta.

**[02:25]** Então, quando nós fazemos uma chamada utilizando aqui esse módulo HTTP, nós recebemos uma resposta e nós podemos utilizá-la nessas verificações. Nós passamos a resposta aqui para esse check e aqui nós passamos, seria um dicionário, um objeto onde nós temos aqui a nossa verificação, nós podemos passar um valor arbitrário aqui, somente para nós identificarmos o que nós estamos verificando, e o valor aqui é uma função, tá? Então nós temos aqui uma função que vai receber aquela resposta, e nós precisamos retornar true ou false aqui, verdadeiro ou falso. Então a primeira verificação é se o status é de 200, se for 200 ok e nós também estamos verificando que o resultado é diferente de uma lista vazia então o body da nossa requisição ele precisa ter pelo menos ou ter mais de 2 bytes porque 2 bytes ali é o nosso abre e fecha chaves, então nós queremos garantir que isso não esteja acontecendo.

**[03:26]** Mas nós precisamos também de fazer o import desse check aqui. Nós vamos importar junto com o sleep. E beleza. Agora nós vamos executar novamente. Eu vou inclusive deixar aqui esse cenário de um custom ID que não existe. Deixa eu aumentar aqui mais um 9 só para garantir. E agora sim vamos executar novamente e pronto execução finalizada e nós temos aqui já os nossos é que está cheques total 3060 nós temos que cinquenta por cento deles foram bem-sucedidos cinquenta por cento falharam porque porque todos os nossos as nossas respostas na retornar o que está 200 porém nós estamos retornando uma lista vazia nós não tivemos nenhum resultado aqui esperado nesse cheque específico certo agora existem outras propriedades que você pode utilizar então basta você executar aqui um console.log para você dar uma olhada nos campos que essa que esse objeto result aqui possui, vamos voltar aqui para um para um valor de um customer que exista, então vamos executar aqui novamente e nós já temos aqui já várias dessas informações deixa eu parar aqui a execução, acho que não tem necessidade mas nós podemos olhar aqui que nós temos primeiro o body da nossa resposta nós temos aqui o status então observe, nós temos o url, remote part, status status text, protocolo headers, então existem muitas informações que nós podemos conferir aqui nesse objeto de resposta, certo? Então utilize isso para garantir que você está de fato testando aquilo que deve ser testado,

**[05:08]** porque às vezes há uma alteração na sua aplicação, você não altera os seus testes de carga, simplesmente executa, você acha que está testando aquele cenário já previamente definidos, porém na verdade há um bug na aplicação, há uma alteração que faz com que o seu resultado não seja preciso assim como você gostaria. Beleza? Ve

---

← [Stages](../m06-teste-de-carga-e-estresse/f411-m06-a05-stages.md) · [Setup e Teardown](../m06-teste-de-carga-e-estresse/f411-m06-a07-setup-e-teardown.md) →
