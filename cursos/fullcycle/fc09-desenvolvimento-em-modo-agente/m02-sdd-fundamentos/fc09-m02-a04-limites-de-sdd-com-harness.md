---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "SDD - Fundamentos"
aula: 4
titulo: "Limites de SDD com Harness"
duracao: "05:16"
status: transcrita
conteudo_id: 17768
video_id: "2e77ef3c-1ba4-413c-afa0-8437487cd5b5"
temas: []
---

# Limites de SDD com Harness

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [SDD - Fundamentos](fc09-m02-sdd-fundamentos.md)

← [Pontos importantes sobre SDD](../m02-sdd-fundamentos/fc09-m02-a03-pontos-importantes-sobre-sdd.md) · [Fases de desenvolvimento do projeto pratico](../m02-sdd-fundamentos/fc09-m02-a05-fases-de-desenvolvimento-do-projeto-pratico.md) →

## Resumo da plataforma

### A zona cinzenta entre produto e processo
SDD não transforma qualquer especificação em geração automática de código. A especificação define com clareza o que deve ser construído, mas o como construir pode aparecer em diferentes camadas: parte disso pertence ao produto, parte pertence ao processo de desenvolvimento mediado por agente. Essa fronteira não é rígida, porque instruções operacionais também podem ser escritas como especificação. O problema central deixa de ser “posso especificar?” e passa a ser “que tipo de coisa estou especificando?”.

### O que pertence à especificação do produto
Retomando a distinção já estabelecida entre spec e mecanismos de controle do agente, a especificação do produto cobre elementos como arquitetura, endpoints, layout e padrões de teste. Esses itens descrevem características do sistema ou critérios diretamente ligados ao resultado esperado. Mesmo quando entram no detalhe do “como fazer”, ainda permanecem semanticamente conectados ao software entregue. Por isso, continuam no núcleo do SDD orientado ao produto.

### O que pertence ao harness
Harness, definido anteriormente, concentra o ambiente e os comportamentos que permitem ao agente executar o trabalho. Instruções como executar a suíte de testes ao final de uma tarefa ou realizar um commit automático descrevem mais o comportamento operacional do agente do que o produto em si. Elas não detalham uma funcionalidade do sistema; regulam a forma como o agente trabalha durante o desenvolvimento. Esse tipo de regra atua como infraestrutura de execução do processo.

### Quando a fronteira fica nebulosa
A separação deixa de ser óbvia quando uma ação operacional afeta diretamente a validação da especificação. Rodar testes, isoladamente, pode ser apenas comportamento do agente; já verificar se os testes cobrem os critérios de aceitação aproxima essa ação da especificação do produto. Nesse ponto, o teste deixa de ser só um passo de rotina e passa a depender de uma definição explícita de como validar o requisito. A nebulosidade surge porque a mesma ação pode ter natureza operacional ou semântica, dependendo do vínculo com os critérios de aceitação.

### Especificar validação aproxima processo e produto
Quando a validação precisa demonstrar aderência aos critérios de aceitação, a especificação tende a incorporar instruções sobre como testar. Isso não significa que todo comportamento do agente vira parte do produto, mas mostra que algumas regras de execução existem para preservar fidelidade à spec. Em outras palavras, certos controles do processo são justificados porque garantem que o resultado implementado continue alinhado ao contrato definido. A fronteira continua existindo, mas passa a ser tratada como uma área de interseção.

### Tratar o projeto como um todo
Na prática, a separação absoluta raramente compensa. O projeto acaba reunindo especificações do que será feito, de como será feito e também do ambiente em que o agente opera. Architecture decision records, documentos de projeto e regras operacionais convivem porque todos influenciam a capacidade de o agente produzir software consistente. A utilidade está menos em isolar categorias com pureza teórica e mais em entender qual papel cada instrução desempenha.

### Isolar o agente para revelar limites
Para observar os limites do SDD com mais clareza, vale partir de um agente sem instruções adicionais de ambiente. Esse cenário “pelado” reduz a interferência do harness e expõe quais problemas aparecem quando o agente depende quase exclusivamente da documentação do projeto. A partir dessas falhas, fica mais fácil identificar quais controles precisam ser adicionados depois. O harness, então, deixa de ser abstração e passa a ser resposta concreta às limitações observadas.

## Transcrição

**[00:00]** Bom, pessoal, a gente estava falando de alguns pontos importantes, principalmente entendendo que SDD não é mágica e também que não é porque eu tenho uma especificação que eu vou conseguir sair gerando um código. Então, eu quero que você entenda a linha de raciocínio que eu estou tomando aqui, porque é uma zona cinzenta. Então, o que acontece? Normalmente, uma especificação, em geral, ela define o que a gente tem que fazer. Eu especifico o que tem que ser feito. Porém, para a gente é fácil inferir e a gente pode também especificar como fazer. Concorda comigo? Ou seja, o que eu tenho que fazer está claramente ali na minha especificação.

**[00:50]** O como fazer é uma outra história, mas isso não significa que isso também não pode ser especificado. Entendeu? Então, a grande sacada aqui é, qual que é o limite que nós temos do como fazer? Eu posso especificar um produto, uma arquitetura, um endpoint, um layout, os padrões de teste? Ok. Mas eu posso especificar que, ao finalizar uma tarefa, a suíte de teste deve ser executada e um commit realizado? Eu posso. Mas eu não sei se você consegue perceber, uma coisa é o que o sistema, tem o que vai ser feito ali no sistema. A outra coisa, ela trabalha muito mais sobre o comportamento do processo de desenvolvimento desse sistema, que em si é um tipo de especificação. Mas semanticamente falando, esse tipo de especificação não tem necessariamente relação direta com o produto em si.

**[01:58]** Sobre os detalhes do produto. Eles têm muito mais em relação a comportamentos e ambientes agentes, que vão ajudar a gente a construir aquele produto baseado naquela especificação. E a grande questão aqui é, se eu especifico que para IA, quando finalizar uma tarefa, rodar o teste... Isso é spec-driven. Então, por isso que eu estou dizendo aqui que existe uma zona cinzenta e eu queria trazer isso aqui para que você refletisse também. Vamos imaginar que eu tenho aqui o meu projeto, com as documentações, com as especificações, com as architecture decision records, os documentos todos que você vai gerando ao longo do tempo, por exemplo, para trabalhar com spec-driven. Por outro lado, eu tenho o ambiente, o comportamento do agente aqui, algo que a gente chama de harness, ou seja, todo o ambiente, todo o ecossistema que a gente vai dar para que o agente consiga fazer a execução do que a gente tem aqui nessa especificação do nosso projeto.

**[03:05]** O ponto aqui, quando a gente está falando de SDD, é até que ponto esse projeto ou essa especificação colabora com o agente ou... até que ponto esse comportamento do agente aqui também pode estar aqui dentro dessas documentações. Entendeu? Ou seja, pedir para fazer um comitê no desenvolvimento com Certeza pode ser um comportamento do agente, mas eventualmente fazer um teste e verificar se esse teste bate com os critérios de aceitação, aí a coisa já fica diferente. Por quê? Testar é uma coisa.

**[03:50]** mas o teste bate com o critério de aceitação. Então, será que eu não teria que ter uma especificação de como testar aqui para ele bater com os critérios de aceitação? Então, essas coisas ficam nebulosas. O grande ponto aqui é como eu separo isso. Então, o fato importante é que, na prática, na minha opinião, você não vai separar. Você vai tratar o seu projeto como um todo. Ou seja, o seu projeto vai ter especificação do que vai ser feito, como vai ser feito e sobre o ambiente e como a gente vai trabalhar. Mas é importante para a gente entender, falando especificamente de SDD, que nós vamos tratar, principalmente aqui nesse capítulo, dessa parte.

**[04:39]** Como que eu consigo gerar essas documentações para eu pedir para o agente desenvolver. E para a gente conseguir fazer isso da forma mais pura, a gente vai fazer isso com o agente, vamos dizer, pelado. Como se o agente não tivesse nenhuma instrução sobre o ambiente em que ele está desenvolvendo. E ao longo do tempo a gente vai começar a perceber quais são os problemas que a gente vai tendo e os controles que nós poderemos ter em relação ao agente. Beleza? Então vamos lá no próximo vídeo para a gente entender como é que vai funcionar essa nossa dinâmica.

---

← [Pontos importantes sobre SDD](../m02-sdd-fundamentos/fc09-m02-a03-pontos-importantes-sobre-sdd.md) · [Fases de desenvolvimento do projeto pratico](../m02-sdd-fundamentos/fc09-m02-a05-fases-de-desenvolvimento-do-projeto-pratico.md) →
