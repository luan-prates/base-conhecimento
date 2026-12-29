---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Helm"
aula: 7
titulo: "Estrutura de Loop"
duracao: "09:53"
status: transcrita
conteudo_id: 177
video_id: "8ca4fd5d-f97d-4665-9572-f66a8b1aa08a"
temas: []
---

# Estrutura de Loop

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Helm](dp15-m23-helm.md)

← [Estrutura If/Else](../m23-helm/dp15-m23-a06-estrutura-if-else.md) · [Named Templates](../m23-helm/dp15-m23-a08-named-templates.md) →

## Transcrição

**[00:00]** Bom, agora aperfeiçoando mais ainda esse nosso chart, eu vou colocar aqui regras de Ingress, para que eu consiga resolver aí o acesso da minha API através de domínio. Eu já tenho aqui o Ingress rodando e estou com o domínio aqui já configurado. Se eu acessar aqui, aula.cube.dev, eu já tenho aqui ó o nginx inglês então a ideia é funcionar tanto com aula kubedev quanto com o api.aula kubedev os dois já estão apontando aqui para o inglês controller só falta colocar as regras de inglês controle só falta colocar as regras de inglês e como eu quero suportar vários domínios eu vou utilizar aqui uma estrutura de repetição do template aqui do Helme então vamos lá primeira coisa aqui é criar o meu inglês então vou criar aqui ó api traçoço English.yaml.

**[01:07]** Pego aqui e crio o meu English. API version networking.k8s.io barra v1 beta 1 ok vou colocar aqui o meu kind em ingress metadata vai ser aqui o meu name name eu vou colocar aqui release.name beleza vou colocar agora o spec e vou colocar a minha rules coloco aqui o spec e coloco as rules no caso já começa colocar aqui a minha estrutura de repetição que eu vou colocar vários rows e coloco aqui no caso o range que vai fazer essa minha estrutura de repetição pegar aqui values.api.ingress

**[02:53]** eu vou colocar aqui e vou colocar a regra de host e no caso host vou pegar aqui o valor desse contexto que no no nome do domínio na verdade http dois pontos path vou botar aqui backend service name aí eu preciso colocar o nome do service se eu colocar aqui ponto release.name ele vai procurar no contexto aqui do objeto que tá na estrutura de repetição para pegar da raiz lá sair dessa estrutura pegar os valores fora dessa estrutura eu preciso colocar aqui o dólar então coloco dólar e vai pegar a release lá corretamente aqui api traço service e aí vai pegar lá o service lá da minha api vou pegar o nome certinho do meu service coloco aqui service port 80 beleza e agora eu preciso alterar também

**[04:33]** o values aqui do meu chart o que eu vou fazer aqui vou colocar o ingress e dois pontos bota aqui os caras que eu vou querer utilizar no caso vai ser o aula Kubedev eu vou só colocar esses aqui eu só vou colocar aqui o aula Kubedev por enquanto para testar ver se funcionou e uma coisa que eu posso fazer aqui também ó mudar esse cara pra que eu não preciso mais dele como vamos testar esse carinha agora vem aqui cadê o upgrade drive run certinho service name minha API cadê o meu service minha API service então tá ok deixa eu limpar aqui e vou executar executo aqui opa, is invalid, not use, when type is, ah rapaz eu tô aqui com o meu load balance, eu tô mudando para o cluster IP, então vou fazer o seguinte, vou dar um uninstall, que eu vou ter que deletar esse service, não tem problema,

**[06:45]** ter que deletar esse service não tem problema desinstalar aqui minha API, desinstalar essa release e agora eu crio novamente install isso porque eu tô querendo tirar de load balance para o cluster ip eu extrair pi, ele não deixa, então eu faço aqui a desinstalação, beleza, kubectl get pods, o bctr, get all, tudo ok agora o meu serviço tá como cluster ip e vamos darar agora a aplicação pegar aqui e colocar barra swag funcionou de boa vem aqui estou numa boa agora deixa eu testar com o api api. não está funcionando ainda fazer funcionar agora vou ver aqui vou adicionar esse cara lá nos meus values lá nos meus velos cadê aqui

**[08:26]** vou botar ele aqui no velos eu posso até fazer o seguinte colocar esse cara com uma lista assim ou colocar assim tanto faz de um jeito ou de outro vai funcionar beleza agora eu vou executar o upgrade upgrade foi, get ingress tem agora os dois ingress funcionando se eu rodar também funciona então aqui eu adicionei o ingress utilizando essa estrutura aqui de repetição que é o range para poder rodar na criação do meu ingress, aí eu consigo colocar quantas hosts eu quiser

---

← [Estrutura If/Else](../m23-helm/dp15-m23-a06-estrutura-if-else.md) · [Named Templates](../m23-helm/dp15-m23-a08-named-templates.md) →
