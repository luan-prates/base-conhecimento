---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Api Gateway"
modulo: "Balanceamento de carga"
aula: 5
titulo: "Criação de load balancers"
duracao: "07:59"
status: transcrita
conteudo_id: 16240
video_id: "3d218640-8888-4b13-9a43-53a345fdc0ec"
temas: []
---

# Criação de load balancers

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Api Gateway](../f408-api-gateway.md) › [Balanceamento de carga](f408-m03-balanceamento-de-carga.md)

← [Algoritmos de balanceamento](../m03-balanceamento-de-carga/f408-m03-a04-algoritmos-de-balanceamento.md) · [Demonstração](../m03-balanceamento-de-carga/f408-m03-a06-demonstracao.md) →

## Transcrição

**[00:00]** Bom, agora que o provisionamento finalizou, vamos dar uma olhada minimamente nos recursos que foram criados. Então, olhando aqui em termos de VPC, então, fui criada aqui uma nova VPC com o nome do módulo mais o nome da demo. Aqui foram criados algumas subnets, tanto subnets privados quanto as subnets públicas. E foram criadas tabelas de rota também para esse projeto, que estão interconectando com os NAT gateways, que foram criados aqui dois, um para cada subnet pública, e o internet gateway, que está aqui, que é o que vai dar acesso à internet por dentro dessas quatro subnets aqui.

**[01:08]** dentro dessas quatro subnets aqui. Indiretamente pelo NAT Gateway quando a gente fala das subnets privadas e através da pública que já tem o acesso direto ali ao Internet Gateway. Adicionalmente aqui, ao final desse provisionamento foram criadas duas instâncias EC2, T2 Micro, duas instâncias pequenas, cada uma dessas com o Apache executando. Então vou entrar aqui em uma para a gente poder dar uma olhada. Vou logar via Session Manager. vou trocar aqui para o root systemctl status apache2 Systemctl status Apache 2. Então aqui o Apache já está executando, vou fechar essa conexão aqui.

**[02:13]** E aqui é onde a gente consegue conferir os dois load balancers que foram criados. São dois load balancers internet-face. Então, hoje, nesse momento, eles estão na rede pública. Ou melhor, na subnet pública. RR de round robin. RR WTD, que é o round robin com peso. E aqui a gente consegue conferir as regras. Então, se eu entrar aqui nesse load balancer, vocês podem ver que ele está apontando para um único target group e esse target group possui dois targets registrados, que são os nossos dois nós, que é o 1 e o 2 e se a gente voltar aqui na lista de load balancers e a gente pegar o nosso load balancer com dois pesos, dá para ver aqui o setup de forward com peso, que está com peso 80 e 20, que corresponde a 80% e 20% do tráfego para o nó 1 e nó 2.

**[03:33]** Agora vamos para o teste. Então aqui seguindo o nosso teste, acho que a primeira coisa que a gente vai fazer é utilizar o AWS CLI para a gente recuperar o DNS name da nossa instância que está com o modelo RobinRobin. E aqui a gente extrai o DNS e aqui a gente extrai só o título de referência e o endereço de IP correspondente a esse DNS. correspondente a esse DNS. Aqui está o DNS do load balancer e o CIP. E aqui para a gente fazer só um pequeno teste de sanidade, talvez, fazer uma requisição. E aqui, quem respondeu nesse contexto aqui foi o nó 2.

**[04:23]** E aqui, quem respondeu nesse contexto aqui foi o nó 2. Na sequência, para a gente demonstrar o comportamento do round robin, a gente vai usar esse script aqui, que ele vai pegar uma amostragem de 20 requisições, utilizando o endereço do DNS que a gente pegou aqui nesses comandos anteriores. E aqui ele vai fazer o quê? Ele vai, no caso aqui, ele vai extrair as tags HTML usando esse comando seed, vai jogar isso para um arquivo de log, a gente vai ordenar esse arquivo de log e a gente vai contar a distribuição de requisições a partir desse teste. Como vocês podem ver, as requisições foram distribuídas, 10 requisições para cada um dos nós.

**[05:23]** 10 requisições para cada um dos nós. Seguindo no nosso laboratório aqui, eu vou fazer a mesma coisa, vou exportar aqui duas variáveis no nosso shell, tanto com o DNS quanto o endereço de IP do outro load balancer que está configurado com regras de peso. Perfeito. Vamos fazer um teste aqui só para a gente entender se isso está funcionando. Ótimo, quem respondeu aqui foi o nó número 1. E agora a gente vai fazer o mesmo teste de amostragem, coletando 20 requisições de amostragem e depois ver no resultado final como ficou a distribuição.

**[06:21]** Ótimo, então dá para ver aqui que ele já fez uma distribuição, ficou até que parecida, né? Vamos testar de novo. Ah, para fazer esse teste... Ótimo, deixa eu só fazer uma coisa. Eu vou deletar o resultado. E aqui a gente executa de novo o teste. É isso. Agora ficou um pouco melhor. Então, agora você pode perceber que a distribuição ficou um pouco diferente.

**[07:19]** Então, ele mandou 15 requisições, que hoje naquela configuração ele está com 80% das requisições para o nó 1. E para o nó 2, ele só mandou 5 requisições. depois ele só mandou cinco requisições. Bom, por final, vamos fazer o cleanup do nosso teste, para a gente não ter tanta incorrência de custo. Então, só executar aqui o comando de delete stack do CloudFormation. Comando enviado. E aí é só você acompanhar a deleção da stack pelo console da Amazon.

---

← [Algoritmos de balanceamento](../m03-balanceamento-de-carga/f408-m03-a04-algoritmos-de-balanceamento.md) · [Demonstração](../m03-balanceamento-de-carga/f408-m03-a06-demonstracao.md) →
