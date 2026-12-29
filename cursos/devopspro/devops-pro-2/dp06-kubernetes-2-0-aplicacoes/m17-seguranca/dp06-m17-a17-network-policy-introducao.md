---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Segurança"
aula: 17
titulo: "Network Policy - Introdução"
duracao: "04:33"
status: transcrita
conteudo_id: 868
video_id: "d29b9e11-59d9-4a60-abe3-523dcb10eef3"
temas: []
---

# Network Policy - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Segurança](dp06-m17-seguranca.md)

← [RBAC - Role e Role Binding](../m17-seguranca/dp06-m17-a16-rbac-role-e-role-binding.md) · [Network Policy - Kind com CNI](../m17-seguranca/dp06-m17-a18-network-policy-kind-com-cni.md) →

## Transcrição

**[00:00]** Bom, agora a gente vai falar sobre um assunto que é muito importante quando a gente fala em segurança do Kubernetes, mas muitas vezes ele é ignorado, e eu sei porque eu já vi isso várias vezes em ambientes de produção, e ele é ignorado muitas vezes por conta de falta de conhecimento em relação ao recurso, mas também por questões de confusão mesmo, principalmente da galera de desenvolvimento, porque envolve algo que é muito delicado, que é rede. Então a gente vai falar aqui sobre Network Policy. O que acontece por padrão no Kubernetes em relação à comunicação de rede? Quando eu tenho aqui, num cluster Kubernetes, vários pods, um cluster kubernetes, vários pods, deixa eu colocar aqui, vários pods aqui rodando no meu cluster kubernetes, por padrão, através dos services, eles são acessíveis por qualquer outro pod.

**[00:58]** Você consegue acessar os seus pods tranquilamente, é claro que através do service, deixa eu botar aqui SVC, você consegue acessar aqui os seus pods, né, de qualquer forma, livremente, sem problema nenhum. específico ele vai ter acesso tranquilamente a qualquer outro pode através do certo ou através do endereço ip que cara você não vai fazer na frente já falou isso aqui algumas vezes e o que acontece em relação a isso cara isso é uma falha de segurança porque mesmo em o que o pote tiver em um outro nem espécie se você colocar o dns DNS o domínio completo, falei DNS, mas não, o domínio completo do do service, o DNS interno do Kubernetes, ele vai resolver e vai conseguir gerar o acesso, você vai conseguir pingar acessar tranquilamente, mas isso é uma falha de segurança, porque se qualquer pod consegue acessar qualquer pode no kubernetes caso eu tenha uma invasão em uma aplicação é quem invadiu pode pingar e outros recursos do meu cluster investigando ali dá pra você descobrir os recursos que estão ativos e consegue pingar e fazer um certo estrago, alcançar vulnerabilidades e fazer um estrago aqui no meu ambiente.

**[02:28]** Então é importante eu criar esses bloqueios para só liberar acesso entre pods que realmente faz sentido aí se comunicar. Por exemplo, a minha aplicação backend comunicar com banco de dados e por aí vai não faz sentido por exemplo eu ter os meus pods em um namespace que é uma aplicação específica se comunicando com outro caso não seja necessário quando a gente fala em micro serviços que se comunicam beleza mas de uma forma geral se não tem regra de negócio que envolva e se comunicarem não faz sentido é aí que entra o network policy aqui ó network policy esse cara ele vai fazer com que você crie as regras que vão bloquear e liberar os acessos aos pods no cluster kubernetes e é importante o seguinte, quando eu trabalho com o Network Policy, ele basicamente é um firewall para os seus pods. Então, você vai trabalhar sempre com regras de Ingress, regras em que eu vou enviar uma requisição para o meu pod e ele vai receber regras de entrada, ou seja, eu estou permitindo a entrada através de uma porta vamos ver aqui que aqui seja uma aplicação web eu tô liberando é a entrada pela porta 80 ou também eu posso colocar regras de égrafo as regras de égrafo é referente a saída. Eu estou liberando que o meu pod aqui, ele pode utilizar, ele pode se comunicar externamente para a porta 80 de um outro pod.

**[04:13]** Então, você pode trabalhar sempre com regras de Ingress e de Egress. Certo? E aí, vai aí da configuração do seu ambiente. Então, entendido isso, o que é, na verdade, o Network Policy, que nada mais é do que um firewall, eu vou mostrar para você na prática no próximo vídeo.

---

← [RBAC - Role e Role Binding](../m17-seguranca/dp06-m17-a16-rbac-role-e-role-binding.md) · [Network Policy - Kind com CNI](../m17-seguranca/dp06-m17-a18-network-policy-kind-com-cni.md) →
