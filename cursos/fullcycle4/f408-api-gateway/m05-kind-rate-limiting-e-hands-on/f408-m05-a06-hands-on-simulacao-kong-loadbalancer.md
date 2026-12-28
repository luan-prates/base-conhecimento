---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Api Gateway"
modulo: "Kind, Rate limiting e Hands-on"
aula: 6
titulo: "Hands on - Simulação Kong loadbalancer"
duracao: "04:14"
status: transcrita
conteudo_id: 16261
video_id: "20a323a1-4739-4ab9-ac3c-aea915db0978"
temas: []
---

# Hands on - Simulação Kong loadbalancer

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Api Gateway](../f408-api-gateway.md) › [Kind, Rate limiting e Hands-on](f408-m05-kind-rate-limiting-e-hands-on.md)

← [Hands on - Simulação AWS e EKS](../m05-kind-rate-limiting-e-hands-on/f408-m05-a05-hands-on-simulacao-aws-e-eks.md) · [Hands on - Load balancer DNS](../m05-kind-rate-limiting-e-hands-on/f408-m05-a07-hands-on-load-balancer-dns.md) →

## Transcrição

**[00:00]** Ok, estamos voltando. Para mim esse provisionamento demorou cerca de uns 10 minutos. Vamos seguir para o próximo passo. Bom, olhando aqui na sequência de comandos, o próximo passo seria a gente configurar o nosso kubiconfig com as credenciais de acesso do cluster. Então eu vou executar esse comando aqui do AWS EKS Update KubiConfig. Vou dar um clear aqui. Maravilha. Atualizado. Se você quiser só testar para ver se o comando está funcionando corretamente, só dar um get nodes para ver os nós servidores que a gente provisionou e aqui já aparece as duas máquinas EC2 que são os dois nós que a gente tem lá provisionado. Seguindo aqui, o próximo comando aqui adiciona o repositório e na sequência a gente faz um update.

**[01:14]** Maravilha. E agora a gente vai instalar o Kong Ingress Controller no nosso ambiente do EKS. Aqui, então, a gente está criando ele com o tipo Load Balancer, para ele poder se integrar ao recurso de Load Balancer da Amazon. E aqui, como a gente usa o AWS Load Balancer Controller, que já está implícito instalado dentro do cluster, pelo fato de a gente ter instalado o EKS, quando a gente especifica essas anotações aqui, com o parâmetro NLB e Internet Facing, o próprio AWS Load Balancer Controller, ele vai criar um network Load Balancer, e ele vai colocar pra gente na subnet pública pública que a gente provisionou via cloud formation tá então vamos provisionar aqui eu vou disparar para ele instalar o kong e também provisionar o network load balancer Vamos só aguardar o retorno do comando.

**[02:37]** Maravilha. Agora, se a gente vier aqui na console em EC2, load balancers, ele está aqui em estado de provisionamento. Você deve estar se perguntando como que ele localizou as subnets, etc. Acho que só para poder mostrar, a gente tagueia as subnets públicas para que o AWS Load Balancer Controller, ele consiga localizar em quais subnets ele pode provisionar o Network Load Balancer Internet Facing nesse caso. Então, se vocês entrarem aqui em subnets no acesso do serviço de VPC, vocês vão ver que vão ter em subnets no acesso do serviço de VPC, vocês vão ver que vão ter quatro subnets criadas, duas privadas e duas públicas.

**[03:31]** E aqui se selecionar uma delas, uma das públicas e vierem tags, eu já tenho aqui especificado as tags indicando que essa é uma role para elástico de balança e plegado com e qual é o cluster que pode provisionar é lobo balanças nessa subnet aqui tá eu vou parar o vídeo e assim queado, a gente continua o setup.

---

← [Hands on - Simulação AWS e EKS](../m05-kind-rate-limiting-e-hands-on/f408-m05-a05-hands-on-simulacao-aws-e-eks.md) · [Hands on - Load balancer DNS](../m05-kind-rate-limiting-e-hands-on/f408-m05-a07-hands-on-load-balancer-dns.md) →
